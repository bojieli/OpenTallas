# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 06:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 4, 'NO-DATA': 38, 'YOUNG': 211, 'EXCLUDED': 3, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-ot_s81sl_leaf__t50-69475 | ot_s81sl_leaf__t50 | 5_1_grt | 0.4 | grt rounds 2 overflow 5:10421 -> 10:3520 | GRT-LABEL: DESIGN-FAIL: overflow 3520 at round 10 > 1000 |  |
| epyc7 | dpkit-serdes__t14-197468 | serdes__t14 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:24755 -> 10:13426 | GRT-LABEL: DESIGN-FAIL: overflow 13426 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 5_1_grt | 7.3 | grt rounds 2 overflow 5:112171 -> 10:3197 | GRT-LABEL: DESIGN-FAIL: overflow 3197 at round 10 > 1000 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2-3024570 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 2.0 | grt rounds 2 overflow 5:17977 -> 10:18073 | GRT-LABEL: DESIGN-FAIL: overflow 18073 at round 10 > 1000 |  |
| epyc10 | ap-render-dpkit-kv3_pc__cl254f2e73__r872e39b5a-160-2680171 | ap-render-dpkit-kv3_pc | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | ap-render-dpkit-kv3_pc__cl5a95b461__r882954158-160-2680594 | ap-render-dpkit-kv3_pc | dump | 1.2 | last meaningful line 1.1 h ago (4/4 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | ap-render-dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c--2050707 | ap-render-dpkit-kv3_pc_v1 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | ap-render-otc-2022615-17364-1756022 | ap-render-otc-2022615-17364 | dump | 2.0 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | ap-render-otc-2022615-17364-2681022 | ap-render-otc-2022615-17364 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4037183 | col_h10_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 32 last 45 rows 13 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-14701 | col_h9_r1__t1 | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-4052775 | dsdv_slice_c3x_C__t1 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3183865 | dsdv_slice_iq_C__t1 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (142/142 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 5_1_grt | 5.1 | last meaningful line 2.5 h ago (161/161 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1826174 | kv3_pc_v1 | 3_5_place_dp | 5.0 | last meaningful line 2.8 h ago (66/66 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2847438 | kv3_pc_v1 | 3_5_place_dp | 12.1 | last meaningful line 4.3 h ago (78/78 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t1-3262864 | ot_s81sl_leaf__t1 | 3_3_place_gp | 0.7 | last meaningful line 0.2 h ago (413/413 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t14-1078148 | ot_s81sl_leaf__t14 | 3_3_place_gp | 2.5 | overflow best 0.3008 last 0.3344 rows 373 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-3111501 | ot_s81sl_leaf__t2 | 3_3_place_gp | 0.8 | overflow best 0.3198 last 0.5709 rows 55 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t23-1382934 | ot_s81sl_leaf__t23 | 3_3_place_gp | 2.3 | overflow best 0.2989 last 0.4551 rows 333 | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-72201 | ot_s81sl_leaf__t26 | 3_3_place_gp | 3.2 | overflow best 0.2993 last 0.371 rows 703 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-3979753 | ot_s81sl_leaf__t28 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8805 last 0.8907 rows 15 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-58050 | ot_s81sl_leaf__t29 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-91253 | ot_s81sl_leaf__t32 | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t33-1828020 | ot_s81sl_leaf__t33 | 3_3_place_gp | 5.0 | overflow best 0.3002 last 0.359 rows 902 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-66826 | ot_s81sl_leaf__t39 | 3_3_place_gp | 3.2 | overflow best 0.2981 last 0.3951 rows 622 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t57-3254617 | ot_s81sl_leaf__t57 | 3_3_place_gp | 0.7 | overflow best 0.3225 last 0.3289 rows 81 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-1066147 | ot_s81sl_leaf__t62 | 3_3_place_gp | 2.5 | overflow best 0.2977 last 0.4576 rows 464 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t66-323796 | ot_s81sl_leaf__t66 | 3_3_place_gp | 3.0 | overflow best 0.3041 last 0.4377 rows 398 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-stage1-3782331 | ot_s81sl_leaf__t69-stage1 | 4_1_cts | 3.6 | last meaningful line 2.3 h ago (6258/6258 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t71-3689267 | ot_s81sl_leaf__t71 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (259/259 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t74-3710704 | ot_s81sl_leaf__t74 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (235/235 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t9-1137571 | ot_s81sl_leaf__t9 | 3_3_place_gp | 2.5 | overflow best 0.2982 last 0.3429 rows 310 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-seqhost__t1-1122182 | seqhost__t1 | 5_2_route | 5.4 | drt_violations best 80452 last 80452 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-1270073 | slw_su_l1 | 5_2_route | 5.3 | last meaningful line 0.1 h ago (279/280 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-1729396 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 5.0 | last meaningful line 3.3 h ago (81/81 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-272530 | svc_hi_dsdv_svc_rs__t6 | 3_4_place_resized | 3.1 | repair_Remaining best 404626 last 404626 rows 40 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | eco2-base-2662899 | eco2-base | signoff | 1.2 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-2022615-17364 | 2022615 | 4_1_cts | 12.6 | repair_Violations best 61 last 92 rows 32 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | otc-2721853-12990 | 2721853 | 6_report | 45.7 | last meaningful line 0.3 h ago (142/142 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3671225-30046 | 3671225 | 5_2_route | 0.5 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | ppr-dpkit-kv3_pc__cl254f2e73__r872e39b5a-160-1726018 | ppr-dpkit-kv3_pc | - | 2.0 |  | NO-DATA: no log found |  |
| epyc10 | ppr-dpkit-kv3_pc__cl5a95b461__r882954158-160-1427925 | ppr-dpkit-kv3_pc | - | 2.2 |  | NO-DATA: no log found |  |
| epyc10 | ppr-dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c--3229854 | ppr-dpkit-kv3_pc_v1 | tcl | 0.7 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | ppr-dpkit-kv3_pc_v1__cl7f648944__r8e08b358d--1095335 | ppr-dpkit-kv3_pc_v1 | tcl | 2.5 | last meaningful line 2.3 h ago (6/6 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | ppr-otc-2022615-17364-2938330 | ppr-otc-2022615-17364 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2340671_pg_95488 | so_2340671_pg_95488 | s2close.queue | 1.3 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | so_2795078_pg_20979 | so_2795078_pg_20979 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | so_3612463_pg_23210 | so_3612463_pg_23210 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | so_3672375_pg_91854 | so_3672375_pg_91854 | pg_check | 0.2 | last meaningful line 0.1 h ago (30/30 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_3764800_pg_22354 | so_3764800_pg_22354 | pg_check | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | ap-render-dpkit-kv3_pc_v1__cl23f6a148-3878282-1884869 | ap-render-dpkit-kv3_pc_v1 | dump | 2.0 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | ap-render-dpkit-kv3_pc_v1__cl23f6a148-3878282-2122746 | ap-render-dpkit-kv3_pc_v1 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | ap-render-otc-2536644-22929-1662769 | ap-render-otc-2536644-22929 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | ap-render-otc-2536644-22929-2122954 | ap-render-otc-2536644-22929 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc13 | ap-render-otc-2539318-21371-1397720 | ap-render-otc-2539318-21371 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-2419061 | cbn_q00 | 5_1_grt | 1.4 | last meaningful line 0.0 h ago (284/286 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-1333534 | dsdv_slice_c1x_C__t4 | 3_1_place_gp_skip_io | 2.5 | overflow best 0.9323 last 0.9323 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | 4_1_cts | 7.1 | last meaningful line 0.1 h ago (8816/8816 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 8.4 | last meaningful line 0.0 h ago (7475/7475 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-3361261 | hd_lep0N | 3_3_place_gp | 0.4 | overflow best 0.2429 last 0.2429 rows 40 | YOUNG: stage 0.4 h < 1 h |  |
| epyc13 | dpkit-hd_lep0N_w-2091103 | hd_lep0N_w | 5_2_route | 1.7 | last meaningful line 0.1 h ago (267/268 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-hd_spn-2043118 | hd_spn | 5_2_route | 1.8 | last meaningful line 0.1 h ago (277/278 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-2909866 | kv3_hg_v1p2 | 5_2_route | 0.9 | last meaningful line 0.0 h ago (403/403 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-3878282 | kv3_pc_v1 | 4_1_cts | 4.2 | last meaningful line 2.8 h ago (8644/8644 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-845390 | kv3_pc_v1 | 2_1_floorplan | 3.1 | repair_Viol best 8515 last 8515 rows 1140 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 5_1_grt | 8.4 | last meaningful line 2.5 h ago (212/215 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-795751 | kv3_sys_c | 6_report | 6.6 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t34-3590155 | ot_s81sl_leaf__t34 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-711086 | ot_s81sl_leaf__t38 | 3_3_place_gp | 3.2 | overflow best 0.2983 last 0.4797 rows 801 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2748109 | ot_s81sl_leaf__t46 | 3_3_place_gp | 1.1 | overflow best 0.3025 last 0.5905 rows 134 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | 5_2_route | 9.6 | drt_violations best 51536 last 51536 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-2743611 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.1 | overflow best 0.3013 last 0.5032 rows 73 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t8-1515294 | ot_s81sl_leaf__t8 | 5_1_grt | 8.4 | last meaningful line 1.0 h ago (281/1288 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-1522994 | sle_hc0 | 5_2_route | 10.7 | drt_violations best 76078 last 76078 rows 1 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-sle_sc_v1__cl115da35f-1111714 | sle_sc_v1 | 5_2_route | 2.8 | last meaningful line 0.1 h ago (266/266 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 4_1_cts | 5.8 | last meaningful line 0.1 h ago (8829/8829 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-260338 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.6 | last meaningful line 1.0 h ago (98/98 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-2536644-22929 | 2536644 | 4_1_cts | 5.2 | repair_Violations best 8 last 8 rows 20 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc13 | otc-3011046-18171 | 3011046 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | ppr-otc-2536644-22929-1649920 | ppr-otc-2536644-22929 | tcl | 2.2 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | ppr-otc-2539318-21371-1389950 | ppr-otc-2539318-21371 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc13 | so_1847485_short_7553f80715 | so_1847485_short_7553f80715 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3058491_pg_3374 | so_3058491_pg_3374 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_3058803_pg_49626 | so_3058803_pg_49626 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | so_3365816_pg_62104 | so_3365816_pg_62104 | pg_check | 0.4 | last meaningful line 0.2 h ago (17/17 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_LP__t2-68360 | dsdv_slice_lepw_mus_LP__t2 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t30-68891 | ot_s81sl_leaf__t30 | 4_1_cts | 0.4 | repair_Violations best 41 last 41 rows 19 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t31-69936 | ot_s81sl_leaf__t31 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (5937/5937 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t52-87326 | ot_s81sl_leaf__t52 | 3_3_place_gp | 0.4 | overflow best 0.3664 last 0.3664 rows 37 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t58-70553 | ot_s81sl_leaf__t58 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (492/492 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | ap-render-dpkit-ot_s81_spine_h9r0a__t1-490438-1930374 | ap-render-dpkit-ot_s81_spine_h9r0a__t1-490438 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-57995 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 5.2 | last meaningful line 2.5 h ago (57/57 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kit-2869302 | kit | 5_1_grt | 5.7 | last meaningful line 1.8 h ago (291/1299 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-native59-3329889 | native59 | 5_2_route | 25.4 | drt_violations best 22344 last 22344 rows 2 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r0a__t1-490438 | ot_s81_spine_h9r0a__t1 | 5_2_route | 5.0 | drt_violations best 42365 last 42365 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t15-3767856 | ot_s81sl_leaf__t15 | 5_2_route | 5.5 | drt_violations best 3563 last 3563 rows 3 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-3405777 | ot_s81sl_leaf__t17 | 3_3_place_gp | 5.7 | overflow best 0.2982 last 0.3413 rows 1269 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-4087042 | ot_s81sl_leaf__t70 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 5_2_route | 9.3 | last meaningful line 0.2 h ago (303/304 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__cl9d029624-2264772 | sle_fw_v1 | 5_2_route | 26.4 | last meaningful line 0.2 h ago (301/302 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v1__clf58b4dfb-761182 | sle_fw_v1 | 5_2_route | 27.1 | drt_violations best 72392 last 72392 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-sle_fw_v2__cl69f5e854-3171708 | sle_fw_v2 | 5_2_route | 25.6 | last meaningful line 0.0 h ago (281/281 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1958357 | slw_fw_v1 | 5_2_route | 26.6 | last meaningful line 0.2 h ago (302/303 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-slw_st_b_v1__cl6357f1cc__pv6ace3e48-3589113 | slw_st_b_v1 | 5_2_route | 25.2 | last meaningful line 0.2 h ago (280/281 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3880109 | svc_lo_dsdv_svc_rs__t4 | 3_4_place_resized | 13.7 | last meaningful line 0.1 h ago (873/873 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | ot-rb-1796460-1-seed.drc | ot-rb-1796460-1-seed.drc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2305692-25964 | 2305692 | s2close.queue | 1.4 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | otc-863799-13035 | 863799 | s2close.queue | 0.5 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | so_1058536_pg_60500 | so_1058536_pg_60500 | s2close.queue | 1.1 | last meaningful line 0.7 h ago (6/6 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | so_1762143_short_30feee2bdf | so_1762143_short_30feee2bdf | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_3693528_pg_77816 | so_3693528_pg_77816 | s2close.queue | 0.7 | last meaningful line 0.4 h ago (3/3 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | so_3910248_pg_20606 | so_3910248_pg_20606 | s2close.queue | 2.8 | last meaningful line 0.7 h ago (6/6 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | so_85505_ff_19957 | so_85505_ff_19957 | s2close.queue | 2.7 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | so_85505_tt_19957 | so_85505_tt_19957 | s2close.queue | 2.7 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | tiles_head14_tiles2_tiles_plan | tiles_head14_tiles2_tiles_plan | plan | 0.3 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ap-render-dpkit-kv3_pc__cl254f2e73__r8b421e514-825-2580998 | ap-render-dpkit-kv3_pc | dump | 1.5 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | ap-render-dpkit-kv3_pc__cl254f2e73__r8b421e514-825-3648869 | ap-render-dpkit-kv3_pc | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc__cl5a95b461__r85c02c25c-816-2583415 | ap-render-dpkit-kv3_pc | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027--2585226 | ap-render-dpkit-kv3_pc_v1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0--2587378 | ap-render-dpkit-kv3_pc_v1 | dump | 1.5 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8422a4b86--2590099 | ap-render-dpkit-kv3_pc_v1 | dump | 1.5 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f--2591698 | ap-render-dpkit-kv3_pc_v1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e--2593169 | ap-render-dpkit-kv3_pc_v1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3--2595031 | ap-render-dpkit-kv3_pc_v1 | dump | 1.5 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | ap-render-otc-3257904-31902-2598458 | ap-render-otc-3257904-31902 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-otc-3257904-31902-914161 | ap-render-otc-3257904-31902 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | ap-render-otc-3361188-15327-2598927 | ap-render-otc-3361188-15327 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q01_s2-3601621 | cbf_q01_s2 | 5_2_route | 6.0 | drt_violations best 120245 last 120245 rows 1 | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2312531 | cbn_q00 | 5_2_route | 3.7 | last meaningful line 0.3 h ago (292/293 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 8.4 | last meaningful line 4.8 h ago (1283/2314 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-970972 | col_h10_r0_p4__t1 | 5_1_grt | 5.5 | last meaningful line 2.5 h ago (1283/2311 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvf724da2a-58904 | col_h10_r1__t1 | 5_2_route | 5.6 | drt_violations best 48306 last 48306 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t1-1949151 | dsdv_slice_c1x_C__t1 | 1_1_yosys_canonicalize | 1.7 | last meaningful line 0.3 h ago (129/129 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1966557 | dsdv_slice_c1x_C__t3 | 1_1_yosys_canonicalize | 1.7 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-1866429 | dsdv_slice_c1x_C__t5 | 1_1_yosys_canonicalize | 1.8 | last meaningful line 0.5 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Ei-209090 | kv3_hub_Ei | 4_1_cts | 9.6 | last meaningful line 0.3 h ago (9397/9397 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Eo-817525 | kv3_hub_Eo | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (9977/9977 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_io_cor_v1-250714 | kv3_io_cor_v1 | abstract_exact | 9.6 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 4_1_cts | 3.3 | last meaningful line 2.5 h ago (376/376 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-816440 | kv3_pc | 3_5_place_dp | 5.6 | last meaningful line 2.5 h ago (127/127 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-889804 | kv3_pc_v1 | 3_5_place_dp | 5.6 | last meaningful line 2.5 h ago (47/47 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2671025 | kv3_pc_v1 | 3_3_place_gp | 4.5 | overflow best 0.0997 last 0.0997 rows 46 | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2252212 | kv3_pc_v1 | 3_4_place_resized | 5.4 | last meaningful line 2.5 h ago (390/390 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-1488223 | kv3_pc_v1 | 3_3_place_gp | 4.7 | overflow best 0.4836 last 0.4836 rows 30 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-794688 | kv3_pc_v1 | 3_5_place_dp | 5.6 | last meaningful line 2.5 h ago (47/47 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-759339 | kv3_pc_v1 | 3_5_place_dp | 5.6 | last meaningful line 2.5 h ago (59/59 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-place-direct-966787 | ot_s81sl_leaf__t11-place-direct | 3_5_place_dp | 3.3 | last meaningful line 2.4 h ago (146/146 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-stage1-1163874 | ot_s81sl_leaf__t11-stage1 | 5_2_route | 2.1 | last meaningful line 0.3 h ago (282/283 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t22-2237631 | ot_s81sl_leaf__t22 | 3_3_place_gp | 1.6 | overflow best 0.3053 last 0.6259 rows 185 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t42-2267768 | ot_s81sl_leaf__t42 | 5_2_route | 1.6 | last meaningful line 0.0 h ago (266/267 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-2036059 | ot_s81sl_leaf__t44 | 3_3_place_gp | 1.7 | overflow best 0.2996 last 0.3489 rows 174 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-652786 | ot_s81sl_leaf__t53 | 5_1_grt | 2.3 | last meaningful line 0.7 h ago (277/1286 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-2249179 | ot_s81sl_leaf__t61 | 3_3_place_gp | 1.6 | overflow best 0.3098 last 0.6519 rows 134 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-stage1-582170 | ot_s81sl_leaf__t69-stage1 | 5_2_route | 3.3 | last meaningful line 0.3 h ago (282/283 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t75-1314016 | ot_s81sl_leaf__t75 | 5_1_grt | 5.5 | last meaningful line 0.5 h ago (280/1285 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t16-860902 | serdes__t16 | 5_1_grt | 2.3 | last meaningful line 0.3 h ago (285/1300 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1480338 | sle_fe_v2 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (11470/11470 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (11470/11470 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | 4_1_cts | 4.0 | last meaningful line 0.1 h ago (5365/5365 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2535642 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.8181 last 0.8181 rows 31 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2083859 | svc_hi_dsdv_svc_rs__t3 | 3_3_place_gp | 1.7 | overflow best 0.8169 last 0.8169 rows 14 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-1533243 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 3.9 | last meaningful line 2.5 h ago (70/70 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | otc-1304446-25500 | 1304446 | 3_5_place_dp | 0.2 | last meaningful line 0.2 h ago (30/30 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1405593-24981 | 1405593 | 3_5_place_dp | 0.1 | last meaningful line 0.1 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3257904-31902 | 3257904 | 4_1_cts | 10.8 | repair_Violations best 36 last 44 rows 15 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | otc-3361188-15327 | 3361188 | 4_1_cts | 10.8 | repair_Violations best 582 last 590 rows 77 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc8 | otc-3542213-15619 | 3542213 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | ppr-dpkit-kv3_pc__cl254f2e73__r8b421e514-825-3099907 | ppr-dpkit-kv3_pc | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | ppr-dpkit-kv3_pc__cl5a95b461__r85c02c25c-816-503764 | ppr-dpkit-kv3_pc | - | 0.5 |  | NO-DATA: no log found |  |
| epyc8 | ppr-dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027--1080072 | ppr-dpkit-kv3_pc_v1 | tcl | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | ppr-dpkit-kv3_pc_v1__cl7f648944__r8422a4b86--4128811 | ppr-dpkit-kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | ppr-otc-332794-29005-371228 | ppr-otc-332794-29005 | 3_5_place_dp | 2.5 | last meaningful line 0.2 h ago (30/30 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | ppr-otc-580789-17279-879338 | ppr-otc-580789-17279 | 3_5_place_dp | 2.2 | last meaningful line 0.2 h ago (51/51 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | so_3346089_pg_25661 | so_3346089_pg_25661 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | so_3799011_short_8d2d531e44 | so_3799011_short_8d2d531e44 | scan | 0.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | so_4007772_pg_41129 | so_4007772_pg_41129 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-ap-render-otc-1639557-11742-1963052-2253274 | ap-render-ap-render-otc-1639557-11742-1963052 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-dpkit-ot_s81_spine_h9r0a__t1-1640948-2918390 | ap-render-dpkit-ot_s81_spine_h9r0a__t1-1640948 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-otc-1639557-11742-1963052 | ap-render-otc-1639557-11742 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-otc-1639557-11742-2919480 | ap-render-otc-1639557-11742 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-otc-809641-2001-2587669 | ap-render-otc-809641-2001 | dump | 1.7 | last meaningful line 1.7 h ago (4/4 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-3464602 | col_h9_r0_p3__t1 | 4_1_cts | 1.1 | last meaningful line 0.0 h ago (6890/6890 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-3226446 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 8.2 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | 5_2_route | 7.2 | drt_violations best 52981 last 52981 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-3232636 | dsdv_slice_lepe_nh_mus_LP__t1 | 6_report | 6.7 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_LP__t2-2726564 | dsdv_slice_lepw_mu_LP__t2 | 5_2_route | 8.3 | drt_violations best 63394 last 63394 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-1477059 | kv3_hgi_v2 | 5_2_route | 2.6 | drt_violations best 26694 last 26694 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 2_4_floorplan_pdn | 4.3 | last meaningful line 0.5 h ago (191/191 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_Wi-2690022 | kv3_hub_Wi | 3_4_place_resized | 4.7 | last meaningful line 0.2 h ago (696/696 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81_spine_h9r0a__t1-1640948 | ot_s81_spine_h9r0a__t1 | 5_1_grt | 10.9 | last meaningful line 2.5 h ago (144/144 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-1486953 | ot_s81sl_leaf__t12 | 5_2_route | 11.0 | drt_violations best 48231 last 48231 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3561534 | ot_s81sl_leaf__t13 | 3_3_place_gp | 1.0 | overflow best 0.3027 last 0.5262 rows 69 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-place-direct-3535864 | ot_s81sl_leaf__t3-place-direct | 3_5_place_dp | 1.0 | last meaningful line 0.1 h ago (156/156 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-2469561 | ot_s81sl_leaf__t36 | 5_1_grt | 1.8 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-3550800 | ot_s81sl_leaf__t37 | 5_1_grt | 1.0 | last meaningful line 0.0 h ago (155/155 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-3485476 | ot_s81sl_leaf__t40 | 5_2_route | 4.2 | drt_violations best 28778 last 28778 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-stage1-328115 | ot_s81sl_leaf__t69-stage1 | 4_1_cts | 3.5 | last meaningful line 2.3 h ago (4943/4943 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-3478661 | ot_s81sl_leaf__t73 | 3_3_place_gp | 1.1 | overflow best 0.3002 last 0.5909 rows 85 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-492894 | ot_s81sl_leaf__t73 | 3_4_place_resized | 5.7 | repair_Remaining best 53457 last 53457 rows 145 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-1389570 | ot_s81sl_leaf__t74 | 6_report | 2.6 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2340695 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 12.6 | last meaningful line 4.3 h ago (97/97 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2819530 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 1.5 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t5-3425998 | svc_hi_dsdv_svc_rs__t5 | 3_4_place_resized | 1.1 | repair_Remaining best 310653 last 310653 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2403166 | svc_hi_dsdv_svc_rs__t6_rs | 5_1_grt | 4.9 | last meaningful line 0.1 h ago (2322/2322 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 11.6 | overflow best 0.2977 last 0.2977 rows 192 | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | otc-1639557-11742 | 1639557 | 4_1_cts | 10.9 | repair_Violations best 33 last 52 rows 37 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-3105838-24376 | 3105838 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-809641-2001 | 809641 | stage1 | 3.1 | last meaningful line 2.9 h ago (3/3 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | ppr-otc-1639557-11742-1942534 | ppr-otc-1639557-11742 | tcl | 2.2 | last meaningful line 2.1 h ago (4/4 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | ap-render-ap-render-dpkit-kv3_pc_v1__cl7f648944__r-1603803 | ap-render-ap-render-dpkit-kv3_pc_v1 | dump | 1.5 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | ap-render-ap-render-dpkit-kv3_pc_v1__cl7f648944__r-1694431 | ap-render-ap-render-dpkit-kv3_pc_v1 | dump | 2.2 | last meaningful line 1.8 h ago (15/15 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl4ea58a5c__r884969661--3223899 | ap-render-dpkit-kv3_pc_v1 | dump | 2.0 | last meaningful line 1.8 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl4ea58a5c__r884969661--520758 | ap-render-dpkit-kv3_pc_v1 | dump | 1.7 | last meaningful line 1.6 h ago (4/4 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r817e6c402--3227795 | ap-render-dpkit-kv3_pc_v1 | dump | 2.0 | last meaningful line 0.9 h ago (4/4 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r817e6c402--514624 | ap-render-dpkit-kv3_pc_v1 | dump | 1.7 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8898d69cf--523149 | ap-render-dpkit-kv3_pc_v1 | - | 1.7 |  | NO-DATA: no log found |  |
| intel2 | ap-render-dpkit-kv3_pc_v1__cl7f648944__r8b2213035--3670796 | ap-render-dpkit-kv3_pc_v1 | dump | 2.7 | last meaningful line 0.9 h ago (4/4 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | colcredit_mergeg | colcredit_mergeg | diag | 3.6 | last meaningful line 1.3 h ago (13/13 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | colcredit_mergeh | colcredit_mergeh | route | 1.3 | last meaningful line 0.8 h ago (311/311 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 5_1_grt | 6.0 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-cbn_q11__cl49ae4555-3449281 | cbn_q11 | 5_2_route | 2.8 | last meaningful line 0.2 h ago (272/272 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1973738 | col_h9_r2__t1 | 5_2_route | 3.7 | last meaningful line 0.4 h ago (1288/1289 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 4_1_cts | 5.1 | last meaningful line 0.2 h ago (12049/12049 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | 4_1_cts | 3.6 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-918419 | dsdv_slice_c1x_C__t6 | 3_1_place_gp_skip_io | 4.3 | overflow best 0.834 last 0.8604 rows 16 | YOUNG: stage 0.2 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t7-437562 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 4.5 | last meaningful line 0.2 h ago (62/62 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-1527583 | dsdv_slice_c1x_C__t8 | 2_4_floorplan_pdn | 4.0 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_Wo-2614939 | kv3_hub_Wo | 3_5_place_dp | 3.3 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2660150 | kv3_pc_v1 | 2_1_floorplan | 3.3 | last meaningful line 2.5 h ago (1343/1343 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2667653 | kv3_pc_v1 | 2_1_floorplan | 3.3 | last meaningful line 2.5 h ago (1343/1343 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-2667953 | kv3_pc_v1 | 2_1_floorplan | 3.3 | last meaningful line 2.5 h ago (1343/1343 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-186137 | kv3_pc_v1 | 3_3_place_gp | 4.7 | overflow best 0.2043 last 0.2043 rows 40 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-2596951 | kv3_pc_v3 | 2_1_floorplan | 3.4 | repair_Viol best 8506 last 8506 rows 1071 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-2938900 | kv3_pv_v12e | 4_1_cts | 5.4 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t43-2426370 | ot_s81sl_leaf__t43 | 3_3_place_gp | 3.4 | overflow best 0.3017 last 0.3652 rows 441 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t5-2859617 | ot_s81sl_leaf__t5 | 3_3_place_gp | 3.2 | overflow best 0.2138 last 0.2209 rows 429 | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t51-2095715 | ot_s81sl_leaf__t51 | 3_3_place_gp | 3.7 | overflow best 0.2994 last 0.4632 rows 393 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t56-2385001 | ot_s81sl_leaf__t56 | 3_3_place_gp | 3.5 | overflow best 0.3036 last 0.553 rows 407 | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t59-2990881 | ot_s81sl_leaf__t59 | 5_1_grt | 3.1 | last meaningful line 0.7 h ago (275/1285 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t67-3092597 | ot_s81sl_leaf__t67 | 3_3_place_gp | 3.0 | overflow best 0.3044 last 0.3817 rows 262 | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | dpkit-serdes__t15__cla2127225-1757923 | serdes__t15 | 5_1_grt | 3.9 | last meaningful line 0.5 h ago (283/1300 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 5_1_grt | 4.8 | last meaningful line 0.0 h ago (160/160 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | 4_1_cts | 4.0 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | dpkit-sle_hc0__cl05696ed1-2274419 | sle_hc0 | 4_1_cts | 3.5 | last meaningful line 0.0 h ago (5857/5858 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-3102084 | svc_hi_dsdv_svc_rs__t1_rs | 4_1_cts | 3.0 | last meaningful line 0.0 h ago (9519/9519 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2922545 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 3.2 | last meaningful line 0.8 h ago (98/98 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | eco2-base-1428864 | eco2-base | - | 4.1 |  | NO-DATA: no log found |  |
| intel2 | otc-2628462-18182 | 2628462 | kvsysc.eco | 3.3 | last meaningful line 0.2 h ago (1331/1331 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | otc-2628502-11380 | 2628502 | kvsysc.eco | 3.3 | last meaningful line 0.2 h ago (1331/1331 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| intel2 | ppr-dpkit-kv3_pc_v1__cl7f648944__r8b2213035--3617100 | ppr-dpkit-kv3_pc_v1 | - | 2.7 |  | NO-DATA: no log found |  |
| intel2 | so_2124199_ff_75014 | so_2124199_ff_75014 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | so_2124199_tt_75014 | so_2124199_tt_75014 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-4062332 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 5.3 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-2191128 | serdes__t15 | 4_1_cts | 1.6 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-serdes__t4-1693271 | serdes__t4 | 4_1_cts | 1.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 13.2 | LEC last write 0.1 h ago | PROGRESS: LEC still writing |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 17.4 | drt_violations best 484 last 484 rows 16 | before-window best 140936, window best 484 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-610191 | slw_fe_v1 | pregrt_ff_hold | 11.1 | repair_TNS best 0 last 0 rows 168 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc14 | dpkit-serdes__t13-71253 | serdes__t13 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-328234 | ot_s81sl_leaf__t16 | 5_1_grt | 2.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-ot_s81sl_leaf__t47-4081999 | ot_s81sl_leaf__t47 | 5_1_grt | 2.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc7 | dpkit-slw_fw_v3-1937220 | slw_fw_v3 | 5_2_route | 26.6 | drt_violations best 6291 last 6291 rows 3 | before-window best 66687, window best 6291 | PROGRESS: drt_violations improved 90.6 % in window |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 4.9 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 13.9 | LEC last write 0.2 h ago | PROGRESS: LEC still writing |  |
| epyc8 | otc-1983679-11332 | 1983679 | 5_1_grt | 6.7 | last meaningful line 5.0 h ago (1217/1285 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 37.2 | drt_violations best 84 last 84 rows 23 | before-window best 901, window best 84 | PROGRESS: drt_violations improved 90.7 % in window |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 12.8 | last meaningful line 0.0 h ago (1279/1279 lines) | PROGRESS: log still growing |  |
