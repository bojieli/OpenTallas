# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 18:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 122, 'NO-DATA': 12, 'KEEP': 140, 'PROGRESS': 12, 'PAUSED': 132}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-651561 | kv3_pc_v1 | 5_1_grt | 5.3 | grt rounds 1 overflow 5:20393 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-3748025 | svc_hi_dsdv_svc_rs__t6_rs | 5_1_grt | 1.8 | grt rounds 2 overflow 5:67601 -> 10:53721 | GRT-LABEL: DESIGN-FAIL: overflow 53721 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_lepw_mu_C__t1-91267 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (194/194 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r889141819-1360865 | kv3_hg_v1__r889141819 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1__r88f4bfb40-1363563 | kv3_hg_v1__r88f4bfb40 | 2_1_floorplan | 0.2 | repair_Viol best 430 last 430 rows 159 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1__r8dffc461a-1367172 | kv3_hg_v1__r8dffc461a | 2_1_floorplan | 0.2 | repair_Viol best 430 last 430 rows 38 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r81da466fe-1368977 | kv3_hg_v1p3__r81da466fe | 2_1_floorplan | 0.1 | repair_Viol best 430 last 430 rows 70 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r838481cd7-1370853 | kv3_hg_v1p3__r838481cd7 | 2_1_floorplan | 0.2 | repair_Viol best 430 last 430 rows 76 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1p3__r8c662a835-1371542 | kv3_hg_v1p3__r8c662a835 | 2_1_floorplan | 0.2 | last meaningful line -0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p4-1371952 | kv3_hg_v1p4 | 2_1_floorplan | 0.2 | repair_Viol best 430 last 430 rows 87 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kv3_hg_v1p6-1373865 | kv3_hg_v1p6 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (71/71 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-1235919 | kv3_pc_v1 | port_bind | 0.2 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1741546 | kv3_pc_v1 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (6752/6752 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 4_1_cts | 0.6 | last meaningful line 0.2 h ago (7151/7151 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 4_1_cts | 1.0 | last meaningful line 0.3 h ago (7182/7182 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 4_1_cts | 0.6 | last meaningful line 0.2 h ago (7184/7184 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 4_1_cts | 1.5 | last meaningful line 0.5 h ago (7265/7265 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-1562314 | ot_s81sl_leaf__t2 | 5_2_route | 1.7 | last meaningful line 0.1 h ago (183/183 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t24__cl2456157b-1363545 | ot_s81sl_leaf__t24 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (297/298 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-223294 | ot_s81sl_leaf__t28 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (157/157 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-3213890 | ot_s81sl_leaf__t32 | 3_3_place_gp | 1.0 | overflow best 0.3028 last 0.4713 rows 119 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-3432167 | ot_s81sl_leaf__t33 | 3_3_place_gp | 0.9 | overflow best 0.3071 last 0.5568 rows 91 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t75-3096198 | ot_s81sl_leaf__t75 | 3_3_place_gp | 1.0 | overflow best 0.6243 last 0.6243 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1364728 | serdes__t15 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (320/320 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-2387835 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 1.3 | last meaningful line 0.8 h ago (99/99 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1582397 | svc_hi_dsdv_svc_rs__t3_rs | STAGE1_ADVISORY | 1.7 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-279950 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 0.5 | last meaningful line 0.1 h ago (87/87 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | so_1000136_ff_570 | so_1000136_ff_570 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_1000136_tt_570 | so_1000136_tt_570 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | so_3916380_pg_65862 | so_3916380_pg_65862 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_4193157_ff_14852 | so_4193157_ff_14852 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_4193157_tt_14852 | so_4193157_tt_14852 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | so_2467624_ff_70348 | so_2467624_ff_70348 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (21/21 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_2467624_tt_70348 | so_2467624_tt_70348 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (21/21 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_579615_short_b7bc11a3f7 | so_579615_short_b7bc11a3f7 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hgi_v4-1537227 | kv3_hgi_v4 | 6_1_fill | 8.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t3-2174827 | ot_s81sl_kv_leaf__t3 | 5_2_route | 1.8 | last meaningful line 0.5 h ago (298/299 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-2175075 | ot_s81sl_leaf__t17 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (305/305 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t23-2175475 | ot_s81sl_leaf__t23 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (301/302 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t25__cl55642d17-2185059 | ot_s81sl_leaf__t25 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (287/287 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t4-2185247 | ot_s81sl_leaf__t4 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (293/294 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2185714 | ot_s81sl_leaf__t40 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (302/303 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t50-2179211 | ot_s81sl_leaf__t50 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (298/299 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__cl958451dd-2179459 | ot_s81sl_leaf__t53 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (297/297 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2182129 | ot_s81sl_leaf__t53 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (291/292 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t55-2182807 | ot_s81sl_leaf__t55 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-2170822 | ot_s81sl_leaf__t70 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (296/296 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t71-2183031 | ot_s81sl_leaf__t71 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (294/295 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t12-2173145 | serdes__t12 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (322/322 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-2516379-21326 | 2516379 | ck_move | 1.6 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | so_1883658_pg_86904 | so_1883658_pg_86904 | pg_check | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_headv3_tiles_plan | tiles_headv3_tiles_plan | plan | 0.8 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | acl-950607 | acl | sqh_s2 | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-960490 | cbx_q10 | 5_2_route | 3.6 | last meaningful line 0.5 h ago (279/280 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_kv512_C__t1-3721496 | dsdv_slice_kv512_C__t1 | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (196/196 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 5_2_route | 15.3 | drt_violations best 50023 last 50023 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-779212 | kv3_pc | 4_1_cts | 1.7 | last meaningful line 0.3 h ago (4673/4673 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-2483954 | kv3_pc_v1 | 5_1_grt | 5.0 | last meaningful line 0.5 h ago (166/166 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-2484352 | kv3_pc_v1 | 5_1_grt | 5.0 | last meaningful line 0.3 h ago (166/166 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t1-636095 | ot_s81sl_leaf__t1 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (177/177 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-trim-check-3117670 | ot_s81sl_leaf__t11-trim-check | fresh_drc | 2.6 | last meaningful line 1.8 h ago (110/110 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t22-652999 | ot_s81sl_leaf__t22 | 4_1_cts | 1.8 | last meaningful line 0.2 h ago (6275/6275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t26-654839 | ot_s81sl_leaf__t26 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (180/180 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t35-656561 | ot_s81sl_leaf__t35 | 5_2_route | 1.8 | last meaningful line 0.5 h ago (289/289 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t36-1110637 | ot_s81sl_leaf__t36 | 4_1_cts | 1.6 | last meaningful line 0.5 h ago (5425/5425 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t43-657273 | ot_s81sl_leaf__t43 | 5_1_grt | 1.8 | last meaningful line 0.5 h ago (300/1307 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-658678 | ot_s81sl_leaf__t44 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (172/172 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t5-660037 | ot_s81sl_leaf__t5 | 5_1_grt | 1.8 | last meaningful line 0.1 h ago (176/176 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-994504 | ot_s81sl_leaf__t51 | 5_2_route | 1.7 | last meaningful line 0.0 h ago (290/290 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-209213 | ot_s81sl_leaf__t61 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8215 last 0.8215 rows 21 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t72-662081 | ot_s81sl_leaf__t72 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1463513 | serdes__t15 | 3_4_place_resized | 1.5 | repair_Remaining best 230341 last 230341 rows 163 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1465652 | serdes__t15 | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (321/1328 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-1455725 | serdes__t4 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (425/425 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-1457132 | serdes__t4 | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (319/1328 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t4-2258846 | serdes__t4 | 3_3_place_gp | 1.1 | overflow best 0.475 last 0.475 rows 56 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-sle_su_c-3377851 | sle_su_c | 3_3_place_gp | 2.5 | overflow best 0.3103 last 0.5328 rows 69 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-662474 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 1.8 | overflow best 0.2975 last 0.3991 rows 161 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1571436 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (314/315 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | gracious_wilbur | gracious_wilbur | fresh_drc | 2.0 | last meaningful line 1.8 h ago (110/110 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_1_grt | 1.6 | last meaningful line 0.8 h ago (1233/1245 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | otc-4012040-10500 | 4012040 | s2close.queue | 3.9 | last meaningful line 3.8 h ago (22/22 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc8 | otc-528329-27440 | 528329 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-579128-9473 | 579128 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | s81disp-eco-t11hc | s81disp-eco-t11hc | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_LP__t2-3736794 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (292/293 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0c__t1-1650912 | ot_s81_spine_h9r0c__t1 | 5_2_route | 2.9 | last meaningful line 0.1 h ago (269/270 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t4-3725588 | ot_s81sl_kv_leaf__t4 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (300/301 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t5-3725660 | ot_s81sl_kv_leaf__t5 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (303/304 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t10-3740542 | ot_s81sl_leaf__t10 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (295/296 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-3741532 | ot_s81sl_leaf__t12 | 5_2_route | 1.8 | last meaningful line 0.5 h ago (297/298 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2311631 | ot_s81sl_leaf__t14 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8846 last 0.8846 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t51-90262 | ot_s81sl_leaf__t51 | 3_3_place_gp | 1.5 | overflow best 0.3053 last 0.3966 rows 201 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t52-1787017 | ot_s81sl_leaf__t52 | 3_3_place_gp | 0.5 | last meaningful line 0.2 h ago (165/165 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t12-1654102 | serdes__t12 | 3_3_place_gp | 0.6 | overflow best 0.3248 last 0.3248 rows 111 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3981341 | svc_hi_dsdv_svc_pvso_entry__t2_rs | STAGE1_ADVISORY | 1.7 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2-108469 | svc_hi_dsdv_svc_rs__t2 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-2085094-15033 | 2085094 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | abstract_exact | 18.0 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | abstract_exact | 17.1 | last meaningful line 0.7 h ago (7/7 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-47604 | dsdv_slice_c1x_C__t10 | 5_1_grt | 0.9 | last meaningful line 0.2 h ago (190/190 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t5-2033670 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 6.5 | last meaningful line 0.8 h ago (50/50 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t9-241531 | dsdv_slice_c1x_C__t9 | STAGE1_ADVISORY | 2.8 | last meaningful line 1.8 h ago (2/2 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2046388 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 6.5 | last meaningful line 0.3 h ago (60/60 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-794310 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (189/189 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p5-1586719 | kv3_hg_v1p5 | 2_1_floorplan | 0.3 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v3-1679945 | kv3_hg_v3 | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (602/602 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1791456 | kv3_hub_C | 1_2_yosys | 0.2 | last meaningful line 0.0 h ago (1252/1252 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Ei-1823464 | kv3_hub_Ei | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wi-2002950 | kv3_hub_Wi | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (563/563 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wo-1909180 | kv3_hub_Wo | 2_1_floorplan | 0.2 | last meaningful line 0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_io_cor-1915607 | kv3_io_cor | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 4_1_cts | 1.5 | last meaningful line 0.1 h ago (7291/7291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 4_1_cts | 1.5 | last meaningful line 0.0 h ago (7123/7123 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 4_1_cts | 1.0 | last meaningful line 0.3 h ago (9340/9340 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-112099 | kv3_pv_v12e | 3_1_place_gp_skip_io | 0.9 | overflow best 0.7986 last 0.7986 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_pv_v12e-1683155 | kv3_pv_v12e | 5_2_route | 4.2 | last meaningful line 0.7 h ago (387/388 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t59-3648059 | ot_s81sl_leaf__t59 | 5_1_grt | 1.2 | last meaningful line 0.1 h ago (1347/1371 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t2-2727876 | serdes__t2 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 3_3_place_gp | 1.5 | overflow best 0.3656 last 0.4316 rows 93 | YOUNG: stage 0.9 h < 1 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-3901463 | sle_ctl | 3_1_place_gp_skip_io | 1.1 | overflow best 0.1592 last 0.1592 rows 43 | YOUNG: stage 1.0 h < 1 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-584364 | sle_ctl | 5_2_route | 2.6 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3862577 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 1.1 | last meaningful line 0.3 h ago (74/74 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1487974 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 0.3 | last meaningful line 0.2 h ago (189/189 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2834857 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 1.4 | last meaningful line 0.7 h ago (203/203 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | ladder-pv-kitM10-3561585 | ladder-pv-kitM10 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (240/240 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | ladder-pv-kitM11-3560660 | ladder-pv-kitM11 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (240/240 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | ladder-pv-kitM12-3559547 | ladder-pv-kitM12 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (241/241 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | ladder-pv-kitM8-3559843 | ladder-pv-kitM8 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (241/241 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | ladder-pv-kitM9-3558942 | ladder-pv-kitM9 | 5_1_grt | 1.2 | last meaningful line 0.2 h ago (240/240 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-1424416-2771 | 1424416 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (6/6 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | otc-3675574-25760 | 3675574 | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (298/1309 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_180770_short_88b5ba4cec | so_180770_short_88b5ba4cec | - | 0.9 |  | NO-DATA: no log found |  |
| intel2 | so_181932_short_49a19a5c05 | so_181932_short_49a19a5c05 | abstract_exact | 0.9 | last meaningful line 0.7 h ago (7/7 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | so_921172_short_b7bc11a3f7 | so_921172_short_b7bc11a3f7 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | ap-ageom-kw-col-h9-r1--t1--cl49d7a23e--pv7466df46-dump-1923251 | col-h9-r1--t1--cl49d7a23e--pv7466df46-dump | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3959386 | col_h10_r1__t1 | 3_4_place_resized | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3949112 | col_h10_r1__t1 | 3_5_place_dp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3785039 | col_h10_r1__t1 | 3_5_place_dp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3822757 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3880199 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-4065786 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3505822 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3576708 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2699652 | col_h9_r0_p3__t1 | 3_5_place_dp | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2706683 | col_h9_r0_p3__t1 | 3_5_place_dp | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-3825741 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-4041499 | col_h9_r0_p4__t1 | 3_3_place_gp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3729291 | col_h9_r0_p5__t1 | 3_3_place_gp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvb22875c0-3690131 | col_h9_r0_p5__t1 | 3_3_place_gp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-386087 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1440083 | col_h9_r1__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3763822 | col_h9_r1__t1 | 3_5_place_dp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-67489 | col_h9_r1__t1 | 3_5_place_dp | 0.6 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3968173 | col_h9_r1__t1 | 3_5_place_dp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvcb813ee7-1433467 | col_h9_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-955729 | col_h9_r1__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1469819 | col_h9_r1__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-106074 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-4175628 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.6 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-56605 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-113682 | col_h9_r2__t1 | 2_4_floorplan_pdn | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1027840-7892 | 1027840 | extract | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1048884-16716 | 1048884 | extract | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-2409584-790 | 2409584 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-3969422-5627 | 3969422 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-4064644-27109 | 4064644 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_3809453_pg_6967 | so_3809453_pg_6967 | pg_check | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 2_4_floorplan_pdn | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 3_1_place_gp_skip_io | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2038234 | col_h10_r1__t1 | 3_3_place_gp | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3530981 | col_h9_r0_p1__t1 | 5_1_grt | 7.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3769526 | col_h9_r0_p2__t1 | 5_2_route | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3769532 | col_h9_r0_p2__t1 | 5_2_route | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3770432 | col_h9_r0_p2__t1 | 5_2_route | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2041062 | col_h9_r0_p4__t1 | 3_1_place_gp_skip_io | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p5__t1__pv35382794-3771553 | col_h9_r0_p5__t1 | 5_2_route | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-1176842-32492 | 1176842 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2209954-30593 | 2209954 | g | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2214895-3259 | 2214895 | g | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2449682-14462 | 2449682 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2458793-62 | 2458793 | g | 0.2 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc13 | otc-2458811-23467 | 2458811 | g | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2501166-32575 | 2501166 | g | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2623942-4886 | 2623942 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-2665846-3276 | 2665846 | g | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-1652762 | col_h10_r0_p4__t1 | 4_2_tapbal_grt | 3.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2467910 | col_h10_r2__t1 | 5_2_route | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-2479403 | col_h10_r2__t1 | 5_2_route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2476466 | col_h10_r2__t1 | 5_2_route | 2.5 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-2497347 | col_h10_r2__t1 | 5_2_route | 2.5 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-2470727 | col_h10_r2__t1 | 5_2_route | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__clac068e56-2521348 | col_h10_r2__t1 | 5_2_route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 4_1_cts | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | 4_2_tapbal_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bab1162-2472196 | col_h9_r1__t1 | 5_1_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2508608 | col_h9_r1__t1 | 5_1_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2469528 | col_h9_r1__t1 | 5_1_grt | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-2519522 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-1912885 | col_h9_r1__t1 | 5_2_route | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2cabd9a9-2000989 | col_h9_r1__t1 | 5_2_route | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2507269 | col_h9_r1__t1 | 5_1_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2015816 | col_h9_r1__t1 | 5_2_route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-2513768 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 4_1_cts | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv49f0ba38-2505027 | col_h9_r1__t1 | 5_1_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-2662627 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4ef1b59c-2510907 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 4_1_cts | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2666076 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-2668763 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8aaf8508-2687687 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 4_1_cts | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 4_1_cts | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 4_1_cts | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 4_1_cts | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 4_1_cts | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 4_1_cts | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 4_1_cts | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 4_1_cts | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 4_1_cts | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 4_1_cts | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 4_1_cts | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 4_1_cts | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 4_1_cts | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 4_2_tapbal_grt | 2.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 4_1_cts | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 4_1_cts | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2515968 | col_h9_r2__t1 | 5_2_route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h10_r1__t1__cld01bb4ae-1428048 | col_h10_r1__t1 | 2_4_floorplan_pdn | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-959500 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-684582 | col_h9_r0_p3__t1 | 3_1_place_gp_skip_io | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p6__t1__pv0012ba28-757955 | col_h9_r0_p6__t1 | 3_3_place_gp | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-911906 | col_h9_r1__t1 | 3_3_place_gp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 5_1_grt | 19.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2977758 | col_h10_r2__t1 | 5_2_route | 0.9 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3490347 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-167862 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf71da13a-144832 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-229710 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-41561 | col_h9_r1__t1 | 3_4_place_resized | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-79416 | col_h9_r1__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-74859 | col_h9_r1__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-4190596 | col_h9_r1__t1 | 3_3_place_gp | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-77557 | col_h9_r1__t1 | 3_3_place_gp | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-3773497 | col_h9_r1__t1 | 3_5_place_dp | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-503578 | col_h9_r2__t1 | 3_3_place_gp | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-325987-150 | 325987 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3312515-1534 | 3312515 | - | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-1706611 | col_h10_r0_p1__t1 | 3_4_place_resized | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-2425384 | col_h10_r1__t1 | 2_3_floorplan_tapcell | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1207218 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-2608501 | col_h9_r0_p1__t1 | 1_2_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-2643587 | col_h9_r0_p1__t1 | 1_2_yosys | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2446838 | col_h9_r0_p4__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvc1b82625-2458920 | col_h9_r0_p5__t1 | 2_1_floorplan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv0012ba28-1711685 | col_h9_r0_p6__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2311871 | col_h9_r1__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2287521-21310 | 2287521 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2828420 | col_h10_r1__t1 | 5_2_route | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-2820400 | col_h10_r2__t1 | 5_2_route | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-1382918 | col_h9_r0_p2__t1 | 2_4_floorplan_pdn | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2842579 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2841540 | col_h9_r0_p4__t1 | 5_1_grt | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_2_route | 7.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2501352 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2465782 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-665401 | col_h9_r2__t1 | abstract_exact | 7.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-3977691-2136 | 3977691 | s2close.queue | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | otc-554116-20175 | 554116 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | signs81-rtB | signs81-rtB | 5_2_route | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3263502 | dsdv_slice_iq_C__t1 | 5_1_grt | 0.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | dpkit-kv3_hgi_v5-1457694 | kv3_hgi_v5 | 5_2_route | 8.1 | drt_violations best 18 last 22 rows 34 | before-window best 45985, window best 18 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-kv3_hgi_v6-1372976 | kv3_hgi_v6 | 5_2_route | 8.3 | drt_violations best 10929 last 10929 rows 3 | before-window best 154204, window best 10929 | PROGRESS: drt_violations improved 92.9 % in window |  |
| epyc14 | dpkit-kv3_hgi_v7-1761641 | kv3_hgi_v7 | 5_2_route | 7.7 | drt_violations best 1686 last 1686 rows 4 | before-window best 221098, window best 1686 | PROGRESS: drt_violations improved 99.2 % in window |  |
| epyc14 | dpkit-kv3_hgi_v8-1499199 | kv3_hgi_v8 | 5_2_route | 8.1 | drt_violations best 103 last 103 rows 15 | before-window best 207543, window best 103 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-serdes__t13-71253 | serdes__t13 | 5_2_route | 12.4 | drt_violations best 8428 last 8428 rows 14 | before-window best 10137, window best 8428 | PROGRESS: drt_violations improved 16.9 % in window |  |
| epyc8 | dpkit-kv3_hub_Eo-817525 | kv3_hub_Eo | 5_2_route | 14.3 | drt_violations best 4555 last 4555 rows 3 | before-window best 55315, window best 4555 | PROGRESS: drt_violations improved 91.8 % in window |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 5_2_route | 15.2 | drt_violations best 0 last 0 rows 21 | PROGRESS: drt_violations reached 0 |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | STAGE1_ADVISORY | 16.3 | last meaningful line 8.5 h ago (2/2 lines) | PROGRESS: computing (1.01 cores), quiet 8.52 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | dpkit-serdes__t16-40444 | serdes__t16 | 5_1_grt | 1.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 5_2_route | 16.8 | drt_violations best 24373 last 24373 rows 2 | before-window best 151945, window best 24373 | PROGRESS: drt_violations improved 84.0 % in window |  |
| intel2 | otc-2614228-30384 | 2614228 | 5_1_grt | 1.6 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | ap-render-otc-1045124-8352-1197350 | ap-render-otc-1045124-8352 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-292132 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.9075 last 0.9121 rows 5 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-native59-1512067 | native59 | 5_2_route | 8.8 | last meaningful line 0.0 h ago (131/131 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t1-4050141 | ot_s81sl_kv_leaf__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.6175 last 0.6175 rows 26 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-2950887 | ot_s81sl_leaf__t2 | 3_3_place_gp | 1.1 | overflow best 0.3198 last 0.5689 rows 43 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-3547062 | ot_s81sl_leaf__t2 | 5_1_grt | 0.9 | last meaningful line 0.2 h ago (187/187 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1934578 | serdes__t15 | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (36/36 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_fw_v1__cl9d029624-781125 | sle_fw_v1 | 4_1_cts | 9.3 | last meaningful line 0.5 h ago (5818/5818 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-1724701 | sle_fw_v1 | 4_1_cts | 8.6 | last meaningful line 0.1 h ago (5877/5877 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-426926 | sle_hc0 | 5_1_grt | 9.5 | last meaningful line 0.0 h ago (152/152 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-2170581 | sle_hc0 | 4_1_cts | 1.4 | last meaningful line 0.6 h ago (98/98 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-419462 | slw_fe_v1 | 4_1_cts | 9.5 | last meaningful line 0.7 h ago (9324/9324 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_fw_v3-2889382 | slw_fw_v3 | 4_1_cts | 7.6 | last meaningful line 0.5 h ago (5473/5473 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-2216816 | slw_su_l1 | 5_2_route | 8.3 | last meaningful line 0.7 h ago (281/282 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | eco2-base-388564 | eco2-base | - | 9.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 25.2 | LEC last write 0.8 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvpc-dpl-kv3_pc_v1__cl4ea58a5c__r8ef700d7c | kvpc-dpl-kv3_pc_v1 | 3_5_place_dp | 0.6 | last meaningful line 0.2 h ago (150/150 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1045124-8352 | 1045124 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1093259-32404 | 1093259 | extract | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1284902-7073 | 1284902 | extract | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1319806-18112 | 1319806 | extract | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1500098-18081 | 1500098 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1539058-27946 | 1539058 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1692980-322 | 1692980 | extract | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2159301-11412 | 2159301 | static | 1.4 | last meaningful line 1.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-254221-27355 | 254221 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3511840-11099 | 3511840 | deck_pin | 0.9 | last meaningful line 0.8 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-3533737-28337 | 3533737 | deck_pin | 0.9 | last meaningful line 0.8 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-4129056-29932 | 4129056 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-418478-29609 | 418478 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-422121-16127 | 422121 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-624803-19637 | 624803 | extract | 0.5 | last meaningful line 0.5 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-668804-6644 | 668804 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-757910-9986 | 757910 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-821947-8787 | 821947 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-otc-3689823-28049-488140 | ppr-otc-3689823-28049 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-bk_sel__t2-208082 | bk_sel__t2 | 5_2_route | 1.8 | last meaningful line 0.1 h ago (330/330 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-cbn_q11__cl49ae4555-2373648 | cbn_q11 | 5_2_route | 4.1 | last meaningful line 1.5 h ago (285/286 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-2075313 | dsdv_slice_c1x_C__t4 | 5_1_grt | 9.4 | last meaningful line 2.0 h ago (281/1287 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-1957976 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.6172 last 0.6172 rows 30 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-1958301 | dsdv_slice_c1x_C__t9 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (88/88 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-1958437 | dsdv_slice_c1x_C__t9 | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (193/193 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1958093 | dsdv_slice_lepw_mus_C__t1 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (88/88 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1958659 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 0.6 | last meaningful line 0.1 h ago (192/192 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-gunit__t1-468746 | gunit__t1 | 5_2_route | 1.6 | last meaningful line 0.5 h ago (1301/1302 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_lep0N-1569643 | hd_lep0N | 3_3_place_gp | 1.0 | overflow best 0.5591 last 0.5591 rows 4 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-hd_lep0N-781986 | hd_lep0N | 5_2_route | 6.0 | drt_violations best 146301 last 146301 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc__cl5a95b461__r882954158-1515898 | kv3_pc | 4_1_cts | 1.0 | last meaningful line 0.3 h ago (4323/4323 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (32/32 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (34/34 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-573107 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.0987 last 0.0987 rows 46 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-581381 | kv3_pc_v1 | 3_3_place_gp | 1.6 | overflow best 0.0979 last 0.0979 rows 46 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-200335 | ot_s81sl_leaf__t34 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (291/292 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t54__cl501e5681-209724 | ot_s81sl_leaf__t54 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (288/289 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-ot_s81sl_leaf__t6-212053 | ot_s81sl_leaf__t6 | 4_1_cts | 1.8 | last meaningful line 0.3 h ago (7423/7423 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-serdes__t14-1199746 | serdes__t14 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.5697 last 0.5697 rows 36 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-serdes__t14-675196 | serdes__t14 | 3_5_place_dp | 1.5 | repair_Violations best 0 last 0 rows 12 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-sle_fw_v2__cl69f5e854-2069420 | sle_fw_v2 | STAGE1_ADVISORY | 9.4 | last meaningful line 2.9 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-sle_sc_v1__cl115da35f-1493522 | sle_sc_v1 | 5_2_route | 5.1 | last meaningful line 1.5 h ago (271/272 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | abstract_exact | 17.8 | last meaningful line 0.9 h ago (9/9 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-3575534 | slw_su_c | 3_3_place_gp | 2.7 | overflow best 0.3008 last 0.6156 rows 188 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3049715 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 3.4 | last meaningful line 0.2 h ago (12557/12557 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-413024 | svc_hi_dsdv_svc_rs__t1 | STAGE1_ADVISORY | 1.7 | last meaningful line 1.0 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-278681 | svc_hi_dsdv_svc_rs__t5 | STAGE1_ADVISORY | 1.7 | last meaningful line 1.0 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-504601 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 1.6 | last meaningful line 0.3 h ago (335/336 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 1.5 | overflow best 0.827 last 0.827 rows 21 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-hg-kitM10-1171466 | ladder-hg-kitM10 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (259/259 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-hg-kitM11-1172890 | ladder-hg-kitM11 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (257/257 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-hg-kitM12-1172071 | ladder-hg-kitM12 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (257/257 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-hg-kitM8-1172644 | ladder-hg-kitM8 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (257/257 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-hg-kitM9-1171779 | ladder-hg-kitM9 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (258/258 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-lep0N-kitM10-1191583 | ladder-lep0N-kitM10 | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (359/361 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-lep0N-kitM11-1193056 | ladder-lep0N-kitM11 | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (364/368 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-lep0N-kitM12-1190398 | ladder-lep0N-kitM12 | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (369/373 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-lep0N-kitM8-1192809 | ladder-lep0N-kitM8 | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (353/355 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | ladder-lep0N-kitM9-1191136 | ladder-lep0N-kitM9 | 5_1_grt | 1.2 | last meaningful line 0.5 h ago (355/357 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | otc-2469682-27299 | 2469682 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (13/13 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2626743 | dsdv_slice_c1x_C__t3 | STAGE1_ADVISORY | 6.5 | last meaningful line 3.6 h ago (2/2 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-220586 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 11.6 | last meaningful line 2.7 h ago (288/1296 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-1919524 | dsdv_slice_lepw_mus_C__t1 | STAGE1_ADVISORY | 3.2 | last meaningful line 2.0 h ago (2/2 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hg-3453583 | kv3_hg | 1_2_yosys | 1.2 | last meaningful line 0.0 h ago (298/298 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v3-1571629 | kv3_hgi_v3 | 6_1_fill | 8.0 | last meaningful line 0.0 h ago (12/12 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t16-1813124 | ot_s81sl_leaf__t16 | STAGE1_ADVISORY | 2.9 | last meaningful line 1.8 h ago (2/2 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t42-2471543 | ot_s81sl_leaf__t42 | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (190/190 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-ot_s81sl_leaf__t65-3983808 | ot_s81sl_leaf__t65 | 3_3_place_gp | 4.6 | overflow best 0.3244 last 0.5563 rows 60 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3872662 | sle_hc0 | 3_3_place_gp | 4.6 | overflow best 0.862 last 0.862 rows 23 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-3690463 | slw_fw_v1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-2644378 | slw_st_b_v1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3621134-8521 | 3621134 | extract | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-3640259-9497 | 3640259 | extract | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-373902 | dsdv_slice_c1x_C__t10 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t6-170997 | dsdv_slice_c1x_C__t6 | sdc_lint | 1.0 | last meaningful line 1.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-464283 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-451717 | dsdv_slice_c1x_C__t8 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_iq_C__t1-1157176 | dsdv_slice_iq_C__t1 | 4_1_cts | 0.6 | last meaningful line 0.5 h ago (79/79 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-646170 | dsdv_slice_kv512_C__t1 | 5_1_grt | 0.8 | last meaningful line 0.5 h ago (177/177 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-426092 | dsdv_slice_lepe_mu_C__t1 | sdc_lint | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 5_2_route | 9.4 | last meaningful line 0.0 h ago (147/147 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-751054 | ot_s81_spine_h9r2__t1 | s2bal | 3.0 | last meaningful line 0.5 h ago (3/3 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-720503 | ot_s81sl_leaf__t40 | 5_2_route | 0.8 | last meaningful line 0.5 h ago (142/142 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl706d9749-4024377 | ot_s81sl_leaf__t54 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (3830/3830 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-2535480 | ot_s81sl_leaf__t68 | 3_3_place_gp | 1.6 | overflow best 0.3034 last 0.3034 rows 249 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | abstract_exact | 21.3 | last meaningful line 3.5 h ago (10/10 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-serdes__t2-2173912 | serdes__t2 | 5_2_route | 1.8 | last meaningful line 0.3 h ago (323/324 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945 | svc_hi_dsdv_svc_rs__t1_rs | 5_1_grt | 1.8 | last meaningful line 1.0 h ago (1304/2315 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1292059-13764 | 1292059 | s2port2 | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2070320-12038 | 2070320 | eco19b | 0.0 | last meaningful line 0.0 h ago (11/11 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | phscan-1079774 | phscan | 5_1_grt | 0.6 | last meaningful line 0.5 h ago (177/177 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t55-2182807-1816417 | ppr-dpkit-ot_s81sl_leaf__t55-2182807 | tcl | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | ppr-dpkit-ot_s81sl_leaf__t71-2183031-1515873 | ppr-dpkit-ot_s81sl_leaf__t71-2183031 | 5_2_route | 0.5 | last meaningful line 0.2 h ago (294/295 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t74-994901 | ot_s81sl_leaf__t74 | 5_2_route | 1.7 | last meaningful line 0.3 h ago (166/166 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1945799-3554 | 1945799 | macros_only.clip | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1977542-7101 | 1977542 | deck_pin | 1.3 | last meaningful line 1.1 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-2052537-20197 | 2052537 | static | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-739152-20307 | 739152 | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-916809-26255 | 916809 | sqh_s2 | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81_spine_h9r0b1__t1-1649941 | ot_s81_spine_h9r0b1__t1 | 4_2_tapbal_grt | 2.9 | repair_Violations best 0 last 0 rows 4 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-254970 | ot_s81sl_leaf__t3 | 5_1_grt | 1.4 | last meaningful line 0.5 h ago (336/1355 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-396938 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.3 | overflow best 0.3218 last 0.3218 rows 37 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-stage1-706511 | ot_s81sl_leaf__t3-stage1 | 5_2_route | 12.0 | drt_violations best 100777 last 100777 rows 1 | before-window best 100777, window best 100777 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-serdes__t16-4167853 | serdes__t16 | 4_1_cts | 1.5 | repair_Violations best 0 last 0 rows 4 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-serdes__t16-597875 | serdes__t16 | 3_3_place_gp | 1.2 | overflow best 0.4739 last 0.4739 rows 62 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ladder-hgi-kitM8-560113 | ladder-hgi-kitM8 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (405/1422 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ladder-hgi-kitM9-560867 | ladder-hgi-kitM9 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (376/1403 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1568654-20036 | 1568654 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (31/31 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1649181-26285 | 1649181 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2121650-20601 | 2121650 | - | 0.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2643596-17044 | 2643596 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-285204-17041 | 285204 | deck_pin | 1.4 | last meaningful line 1.3 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-305502-28931 | 305502 | macros_only.clip | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-348186-28333 | 348186 | macros_only.clip | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-987147-22164 | 987147 | macros_only_1 | 1.0 | last meaningful line 0.0 h ago (137/137 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
