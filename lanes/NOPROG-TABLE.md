# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-07 09:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'GRT-LABEL': 3, 'NO-DATA': 23, 'YOUNG': 180, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 31}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-ot_s81sl_leaf__t33-1828020 | ot_s81sl_leaf__t33 | 3_3_place_gp | 7.5 | overflow best 0.3002 last 0.3119 rows 1316 | before-window best 0.3044, window best 0.3002 | NO-PROGRESS: overflow best 0.3002 vs 0.3044 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-col_h10_r0_p4__t1__pv07945c1e-990045 | col_h10_r0_p4__t1 | 5_1_grt | 10.9 | last meaningful line 7.3 h ago (1283/2323 lines) | NO-PROGRESS: no new non-iteration log line for 7.3 h | REPORT-ONLY: lane-own kit (CODEX3-SPINE decides; n |
| epyc10 | dpkit-ot_s81sl_leaf__t29-58050 | ot_s81sl_leaf__t29 | 5_1_grt | 2.5 | grt rounds 2 overflow 5:33560 -> 10:22022 | GRT-LABEL: DESIGN-FAIL: overflow 22022 at round 10 > 1000 |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1497558 | kv3_pc_v1 | 5_1_grt | 10.9 | grt rounds 0 overflow  | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-492894 | ot_s81sl_leaf__t73 | 5_1_grt | 8.2 | grt rounds 2 overflow 5:27856 -> 10:16412 | GRT-LABEL: DESIGN-FAIL: overflow 16412 at round 10 > 1000 |  |
| epyc10 | ap-ageom-kw-sle-sc-v1--cl115da35f-dump-472609 | sle-sc-v1--cl115da35f-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-456273 | col_h10_r1__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-4037183 | col_h10_r2__t1 | 5_2_route | 2.7 | drt_violations best 30501 last 30501 rows 1 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p1__t1__pva2e3974f-3598086 | col_h9_r0_p1__t1 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.4108 last 0.4108 rows 32 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-454192 | col_h9_r0_p2__t1 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3592753 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.7 | overflow best 0.3192 last 0.3192 rows 25 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-3934970 | col_h9_r0_p2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (757/757 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-3610466 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.6 | overflow best 0.4438 last 0.4438 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-69226 | col_h9_r0_p4__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (512/512 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-14701 | col_h9_r1__t1 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (1280/1281 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-3604720 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (71/73 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-3619032 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-3622999 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvf390b1f5-81970 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 94 last 94 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c3x_C__t1-4052775 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 2.7 | last meaningful line 1.5 h ago (135/135 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-3183865 | dsdv_slice_iq_C__t1 | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (8701/8701 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc__cl254f2e73__r872e39b5a-1601235 | kv3_pc | 5_1_grt | 7.6 | last meaningful line 0.1 h ago (198/211 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1826174 | kv3_pc_v1 | 3_5_place_dp | 7.5 | last meaningful line 5.3 h ago (66/66 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-native59-1093231 | native59 | 3_5_place_dp | 1.8 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_kv_leaf__t1-365021 | ot_s81sl_kv_leaf__t1 | 5_1_grt | 2.3 | last meaningful line 0.2 h ago (280/1287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t1-3262864 | ot_s81sl_leaf__t1 | 3_3_place_gp | 3.2 | overflow best 0.3004 last 0.4915 rows 357 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t14-837923 | ot_s81sl_leaf__t14 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (8126/8126 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t2-3111501 | ot_s81sl_leaf__t2 | 3_3_place_gp | 3.3 | overflow best 0.2995 last 0.4047 rows 667 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t28-3979753 | ot_s81sl_leaf__t28 | 3_3_place_gp | 2.8 | overflow best 0.3018 last 0.5387 rows 385 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t32-91253 | ot_s81sl_leaf__t32 | 3_3_place_gp | 2.5 | overflow best 0.3028 last 0.5295 rows 363 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t39-66826 | ot_s81sl_leaf__t39 | 3_3_place_gp | 5.7 | overflow best 0.2981 last 0.495 rows 1163 | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t57-3254617 | ot_s81sl_leaf__t57 | 3_3_place_gp | 3.2 | overflow best 0.3009 last 0.4962 rows 761 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-840327 | ot_s81sl_leaf__t62 | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (9018/9018 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-1882763 | sle_fw_v1 | 3_4_place_resized | 1.5 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_hc0__cl05696ed1-426926 | sle_hc0 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-419462 | slw_fe_v1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-3711420 | slw_fw_v3 | 3_3_place_gp | 0.6 | overflow best 0.4772 last 0.4778 rows 13 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-slw_su_l1__clcc9d0155-3228656 | slw_su_l1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-272530 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 5.6 | last meaningful line 2.0 h ago (85/85 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | eco2-base-388564 | eco2-base | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-3318670-30111 | 3318670 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-3743341-25527 | 3743341 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-3978162-25313 | 3978162 | 6_report | 0.4 | last meaningful line 0.3 h ago (189/189 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-cbn_q00__cl622f65d2-2419061 | cbn_q00 | 5_2_route | 3.9 | drt_violations best 101409 last 101409 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-4165901 | dsdv_slice_c1x_C__t9 | 5_1_grt | 9.6 | last meaningful line 0.0 h ago (294/296 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1497384 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 10.9 | last meaningful line 0.3 h ago (288/1292 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-3971653 | hd_lep0N | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (10344/10344 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N_w-2091103 | hd_lep0N_w | generate_abstract | 4.2 | last meaningful line -0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hg_v1p2-2909866 | kv3_hg_v1p2 | 5_2_route | 3.4 | drt_violations best 82162 last 82162 rows 1 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t3-3824017 | ot_s81sl_leaf__t3 | 3_3_place_gp | 2.4 | overflow best 0.2993 last 0.5587 rows 420 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t65-3671505 | ot_s81sl_leaf__t65 | generate_abstract | 12.0 | last meaningful line -0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t7-2743611 | ot_s81sl_leaf__t7 | 3_3_place_gp | 3.6 | overflow best 0.2977 last 0.3554 rows 851 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl19bb38ef-2090202 | slw_su_c | 5_1_grt | 8.3 | last meaningful line 0.6 h ago (294/1302 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-47637 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 1.9 | overflow best 0.1963 last 0.1963 rows 42 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-260338 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.1 | last meaningful line 3.5 h ago (98/98 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | otc-1493237-1264 | 1493237 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-1832028-9648 | 1832028 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-2008690-11973 | 2008690 | def | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2012859-10092 | 2012859 | parent | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-734861-18068 | 734861 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc13 | so_1350265_pg_81608 | so_1350265_pg_81608 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-220586 | dsdv_slice_lepe_nh_mus_C__t1 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi-990342 | kv3_hgi | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (166/166 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v1__cl141fc26e-553679 | kv3_hgi_v1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (4358/4359 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v1__cl42bc8b12-555714 | kv3_hgi_v1 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (4672/4672 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v2__cle0015330-977707 | kv3_hgi_v2 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v3-562065 | kv3_hgi_v3 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (221/221 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v4-565685 | kv3_hgi_v4 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (159/159 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v5-568526 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v6-572190 | kv3_hgi_v6 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (189/189 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v7-575678 | kv3_hgi_v7 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v8-578344 | kv3_hgi_v8 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (169/169 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t30-68891 | ot_s81sl_leaf__t30 | abstract_exact | 2.9 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t31-69936 | ot_s81sl_leaf__t31 | abstract_exact | 2.9 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t58-70553 | ot_s81sl_leaf__t58 | 5_2_route | 2.9 | drt_violations best 49446 last 49446 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-serdes__t13-71253 | serdes__t13 | 5_2_route | 2.9 | drt_violations best 198812 last 198812 rows 1 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | so_851675_pg_8d2d531e44 | so_851675_pg_8d2d531e44 | pg_check | 0.5 | last meaningful line 0.1 h ago (27/27 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-1455036 | col_h10_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-1153032 | col_h10_r1__t1 | 4_1_cts | 0.2 | last meaningful line -0.0 h ago (3795/3795 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1256618 | col_h10_r1__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r1__t1__cld01bb4ae-1463173 | col_h10_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv697f40c9-585553 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.6 | overflow best 0.3934 last 0.3941 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-612958 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.6 | overflow best 0.4285 last 0.4285 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-607189 | col_h9_r0_p2__t1 | 3_4_place_resized | 0.6 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-867189 | col_h9_r0_p3__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (5625/5625 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-874507 | col_h9_r0_p5__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (509/509 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1006070 | col_h9_r0_p5__t1 | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (712/712 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-281582 | col_h9_r2__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1163/1163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv14626557-300889 | col_h9_r2__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1158/1158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-273368 | col_h9_r2__t1 | 5_1_grt | 0.8 | last meaningful line -0.0 h ago (1160/1160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-309806 | col_h9_r2__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1154/1154 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-317131 | col_h9_r2__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1161/1161 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-312813 | col_h9_r2__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1163/1163 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-1188930 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-2809421 | dsdv_slice_kv512_C__t1 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5954/5954 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_spine_h9r2__t1-1402919 | ot_s81_spine_h9r2__t1 | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (138/138 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t16-328234 | ot_s81sl_leaf__t16 | 5_2_route | 5.0 | drt_violations best 42092 last 42092 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t17-323430 | ot_s81sl_leaf__t17 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t23-4137185 | ot_s81sl_leaf__t23 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7925/7925 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-2226090 | ot_s81sl_leaf__t40 | 5_2_route | 2.0 | last meaningful line 0.1 h ago (285/286 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t70-4087042 | ot_s81sl_leaf__t70 | 5_2_route | 5.2 | last meaningful line 0.3 h ago (290/291 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t1__clfe1f0815-1332196 | serdes__t1 | 5_2_route | 11.8 | drt_violations best 143230 last 143230 rows 1 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t5_att-692679 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 7.4 | last meaningful line 2.5 h ago (296/1301 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-2172870-28278 | 2172870 | s2close.queue | 2.1 | last meaningful line 0.8 h ago (11/11 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-551607-25657 | 551607 | drcfix | 0.7 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-891339-16879 | 891339 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (17/17 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_head14pg_tiles_tiles_t14_12 | tiles_head14pg_tiles_tiles_t14_12 | drt | 0.3 | last meaningful line 0.0 h ago (1223/1223 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | tiles_headv2_tiles_plan | tiles_headv2_tiles_plan | plan | 0.3 | last meaningful line 0.1 h ago (127/127 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ap-ageom-kw-kv3-pc--cl5a95b461--r85c02c25c-dump-274699 | kv3-pc--cl5a95b461--r85c02c25c-dump | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbn_q00__cldbcda913-2312531 | cbn_q00 | 5_2_route | 6.2 | drt_violations best 16011 last 16011 rows 2 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-cbx_q10__cl89936551-4173440 | cbx_q10 | 5_2_route | 2.2 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-365153 | col_h10_r0_p1__t1 | 5_1_grt | 9.8 | last meaningful line 4.0 h ago (1289/2312 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-970972 | col_h10_r0_p4__t1 | 5_1_grt | 8.0 | last meaningful line 5.0 h ago (1283/2325 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-224922 | col_h10_r1__t1 | port_bind | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-829976 | col_h9_r0_p2__t1 | 3_3_place_gp | 0.7 | overflow best 0.3644 last 0.3644 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-857907 | col_h9_r0_p3__t1 | 3_3_place_gp | 0.7 | last meaningful line -0.0 h ago (365/365 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-3215271 | col_h9_r0_p3__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-3232232 | col_h9_r0_p3__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3246256 | col_h9_r0_p3__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (309/309 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-3263717 | col_h9_r0_p3__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (304/304 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-3226970 | col_h9_r0_p4__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (431/431 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-921246 | col_h9_r0_p4__t1 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5826/5826 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-1935117 | col_h9_r0_p4__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (4934/4934 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvbca8d846-1026754 | col_h9_r0_p5__t1 | 3_3_place_gp | 0.6 | last meaningful line -0.0 h ago (8/8 lines) | YOUNG: evidence -0.0 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3270021 | col_h9_r0_p5__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-887517 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t1-1949151 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 4.2 | last meaningful line 0.0 h ago (234/234 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t3-1966557 | dsdv_slice_c1x_C__t3 | 3_3_place_gp | 4.2 | last meaningful line 0.0 h ago (363/363 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t5-1866429 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 4.3 | overflow best 0.7043 last 0.7748 rows 18 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_hub_Eo-817525 | kv3_hub_Eo | 5_1_grt | 4.8 | last meaningful line 0.1 h ago (168/168 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc__cl254f2e73__r8b421e514-825838 | kv3_pc | 4_1_cts | 5.8 | last meaningful line 0.0 h ago (387/387 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-889804 | kv3_pc_v1 | 3_5_place_dp | 8.1 | last meaningful line 0.2 h ago (66/66 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-2252212 | kv3_pc_v1 | 3_5_place_dp | 7.9 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-794688 | kv3_pc_v1 | 3_5_place_dp | 8.1 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-759339 | kv3_pc_v1 | 3_5_place_dp | 8.1 | last meaningful line 0.1 h ago (79/79 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t11-stage1-1163874 | ot_s81sl_leaf__t11-stage1 | 5_2_route | 4.6 | drt_violations best 37171 last 37171 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t42-2267768 | ot_s81sl_leaf__t42 | 5_2_route | 4.1 | drt_violations best 11 last 15 rows 47 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t43-4044437 | ot_s81sl_leaf__t43 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (245/245 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1004842 | ot_s81sl_leaf__t44 | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (223/223 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t51-2880048 | ot_s81sl_leaf__t51 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (6089/6089 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t56-2885687 | ot_s81sl_leaf__t56 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (329/329 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t61-2249179 | ot_s81sl_leaf__t61 | 3_3_place_gp | 4.1 | overflow best 0.3051 last 0.6539 rows 557 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-4048829 | ot_s81sl_leaf__t66 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t69-stage1-582170 | ot_s81sl_leaf__t69-stage1 | 5_2_route | 5.8 | last meaningful line 0.8 h ago (292/293 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-4052196 | ot_s81sl_leaf__t9 | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_fe_v2-1541928 | sle_fe_v2 | 5_2_route | 5.7 | last meaningful line 0.1 h ago (284/284 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_fw_v3-882696 | sle_fw_v3 | 5_1_grt | 6.5 | last meaningful line 0.5 h ago (280/1295 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-91501 | sle_hc0 | synth_odb_v | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-2535642 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 4.0 | last meaningful line 0.3 h ago (73/73 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2_att-4065670 | svc_hi_dsdv_svc_rs__t2_att | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (10513/10513 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3-2083859 | svc_hi_dsdv_svc_rs__t3 | 3_5_place_dp | 4.2 | last meaningful line 1.0 h ago (98/98 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | otc-1678334-2471 | 1678334 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc8 | so_2808046_ff_31447 | so_2808046_ff_31447 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_2808046_tt_31447 | so_2808046_tt_31447 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (15/15 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_3113735_short_9f446be56c | so_3113735_short_9f446be56c | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_3969169_short_28db8a92fd | so_3969169_short_28db8a92fd | abstract_exact | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-308148 | col_h10_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (92/92 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-312037 | col_h10_r1__t1 | 4_1_cts | 0.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3672039 | col_h9_r0_p1__t1 | 3_3_place_gp | 0.7 | overflow best 0.2581 last 0.2581 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-3942978 | col_h9_r0_p2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (1163/1163 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3945196 | col_h9_r0_p2__t1 | 4_1_cts | 0.5 | last meaningful line 0.0 h ago (1084/1084 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-3464602 | col_h9_r0_p3__t1 | 5_1_grt | 3.6 | last meaningful line 0.5 h ago (1285/2294 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-3677995 | col_h9_r0_p4__t1 | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (6100/6100 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pv8995e794-40319 | col_h9_r0_p5__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (526/526 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf71da13a-51734 | col_h9_r0_p5__t1 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (527/527 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-1900 | col_h9_r0_p5__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8571 last 0.8571 rows 6 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__cl87f3ff59-3955237 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (71/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-3422212 | col_h9_r2__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1158/1158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-3429270 | col_h9_r2__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1193/1193 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv4754d912-3432441 | col_h9_r2__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1160/1160 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-3447465 | col_h9_r2__t1 | 5_1_grt | 0.8 | last meaningful line 0.0 h ago (1193/1193 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvf57acd2b-3963125 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 | last meaningful line 0.0 h ago (97/97 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_LP__t2-1719317 | dsdv_slice_lepe_mu_LP__t2 | s2close.queue | 9.7 | last meaningful line 0.4 h ago (4/4 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hub_C-3327114 | kv3_hub_C | 3_3_place_gp | 6.8 | overflow best 0.0985 last 0.0985 rows 89 | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_kv_leaf__t2-2050418 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 15.3 | last meaningful line 0.3 h ago (336/336 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t13-3561534 | ot_s81sl_leaf__t13 | 5_1_grt | 3.5 | last meaningful line 0.0 h ago (158/158 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-stage1-706511 | ot_s81sl_leaf__t3-stage1 | 5_2_route | 2.5 | last meaningful line 0.2 h ago (296/296 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-3027010 | ot_s81sl_leaf__t36 | 3_3_place_gp | 1.1 | overflow best 0.3057 last 0.5172 rows 175 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t67-322805 | ot_s81sl_leaf__t67 | reg_fanout | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-3478661 | ot_s81sl_leaf__t73 | 3_5_place_dp | 3.6 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t75-4030867 | ot_s81sl_leaf__t75 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t8-3319466 | ot_s81sl_leaf__t8 | 3_3_place_gp | 0.9 | overflow best 0.3194 last 0.3194 rows 37 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3880911 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 0.5 | overflow best 0.8033 last 0.8148 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2819530 | svc_hi_dsdv_svc_rs__t4_att | 3_5_place_dp | 4.0 | last meaningful line 0.1 h ago (123/123 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t5-3425998 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.6 | last meaningful line 2.0 h ago (82/82 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t6_rs-2403166 | svc_hi_dsdv_svc_rs__t6_rs | 5_1_grt | 7.4 | last meaningful line 2.3 h ago (2436/3444 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | otc-3774924-27083 | 3774924 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | so_320568_short_7f5c9e6ec7 | so_320568_short_7f5c9e6ec7 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_340541_short_f6e03dc3ea | so_340541_short_f6e03dc3ea | stage1 | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | so_3496449_pg_68788 | so_3496449_pg_68788 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3796103_short_b82fabb6a3 | so_3796103_short_b82fabb6a3 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_3927549_pg_42025 | so_3927549_pg_42025 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_4035914_pg_11247 | so_4035914_pg_11247 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_4166067_pg_69263 | so_4166067_pg_69263 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbf_q00_s2-883277 | cbf_q00_s2 | 5_2_route | 8.5 | last meaningful line 0.1 h ago (292/293 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-cbn_q11__cl49ae4555-3449281 | cbn_q11 | 5_2_route | 5.3 | drt_violations best 67956 last 67956 rows 1 | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-1973738 | col_h9_r2__t1 | abstract_exact | 6.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-coll_core-3575637 | coll_core | 5_2_route | 7.6 | last meaningful line 0.2 h ago (287/288 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2127524 | dsdv_slice_c1x_C__t10 | 4_1_cts | 6.1 | last meaningful line 0.1 h ago (6541/6541 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t8-1527583 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 6.5 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v12e-2938900 | kv3_pv_v12e | 4_1_cts | 7.9 | last meaningful line 0.3 h ago (12974/12974 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-4144577 | serdes__t3 | 5_2_route | 7.3 | last meaningful line 0.5 h ago (293/294 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-1491529 | sle_ctl | 4_1_cts | 6.5 | last meaningful line 0.1 h ago (16057/16057 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-3102084 | svc_hi_dsdv_svc_rs__t1_rs | 5_1_grt | 5.5 | last meaningful line 1.2 h ago (1281/2286 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t2-3024570 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 4.5 | last meaningful line 3.0 h ago (1283/2293 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | otc-3831698-28337 | 3831698 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | so_675641_ff_9612 | so_675641_ff_9612 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | so_675641_tt_9612 | so_675641_tt_9612 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-448326 | col_h10_r1__t1 | 4_1_cts | 0.0 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-248875 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-col_h9_r2__t1__clb8d86cd5__pvb2cd22a7-876547 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.5 |  | KEEP: col_h9_r2__t1__clb8d86cd5__pvb2cd22a7	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-4062332 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 7.8 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-926337 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv0012ba28-3941978 | col_h9_r0_p6__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 10 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-3592968 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.7 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv37074264-3609543 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv467913cc-3944788 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3612564 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv8b5a5980-3615562 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-81601 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-78121 | col_h9_r2__t1 | 4_1_cts | 0.2 | repair_Violations best 0 last 0 rows 4 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-3948781 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pvfb42a1ad-3951424 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 15.7 | LEC last write 0.0 h ago | PROGRESS: LEC still writing |  |
| epyc10 | otc-2749177-24129 | 2749177 | 5_2_route | 19.9 | drt_violations best 484 last 1124 rows 19 | before-window best 140936, window best 484 | PROGRESS: drt_violations improved 99.7 % in window |  |
| epyc13 | dpkit-kv3_pc_v1__cl23f6a148-3878282 | kv3_pc_v1 | 4_1_cts | 6.7 | last meaningful line 5.3 h ago (8644/8644 lines) | PROGRESS: log still growing |  |
| epyc13 | otc-2536644-22929 | 2536644 | 4_1_cts | 7.7 | repair_Violations best 8 last 8 rows 20 | before-window best 64, window best 8 | PROGRESS: repair_Violations improved 87.5 % in window |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-878919 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-958786 | col_h9_r2__t1 | 4_1_cts | 0.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-595276 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvcf44b14c-964910 | col_h9_r2__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 5 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-1004403 | col_h9_r2__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-1018109 | col_h9_r2__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-987946 | col_h9_r2__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0486b40-1041510 | col_h9_r2__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve171243a-1015216 | col_h9_r2__t1 | 4_1_cts | 0.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | kvcore-qkd_ectlk_q0_tagcap__216x172.8_-1970064-lec | kvcore-qkd_ectlk_q0_tagcap__216x172.8_ | lec | 16.4 | LEC last write 0.0 h ago | PROGRESS: LEC still writing |  |
| epyc9 | dpkit-KIT-2950114 | KIT | 5_2_route | 39.7 | drt_violations best 63 last 63 rows 24 | before-window best 901, window best 63 | PROGRESS: drt_violations improved 93.0 % in window |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv8d57997d-3419327 | col_h9_r2__t1 | 5_1_grt | 0.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv22267ca0-3956013 | col_h9_r2__t1 | 4_1_cts | 0.5 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv843b0fff-3443504 | col_h9_r2__t1 | 5_1_grt | 0.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvc6132d1e-3451103 | col_h9_r2__t1 | 5_1_grt | 0.8 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3709997 | col_h9_r2__t1 | 4_2_tapbal_grt | 0.6 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-355147 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 14.1 | overflow best 0.2105 last 0.4287 rows 387 | before-window best 0.6368, window best 0.2105 | PROGRESS: overflow improved 66.9 % in window |  |
