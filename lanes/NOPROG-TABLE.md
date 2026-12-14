# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'YOUNG': 65, 'NO-DATA': 33, 'KEEP': 13, 'PROGRESS': 33}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-2362814-6845 | 2362814 | grt_route | 12.2 | repair_TNS best 1.56134e+06 last 1.56134e+06 rows 2 | before-window best 1.56297e+06, window best 1.56134e+06 | NO-PROGRESS: repair_TNS best 1.56134e+06 vs 1.56297e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-LANE decides; never |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 29.9 | last meaningful line 20.6 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 20.6 h | WOULD-CANCEL (report mode) |
| epyc8 | otc-2467822-30324 | 2467822 | run | 20.4 | repair_TNS best 882755 last 882755 rows 2 | before-window best 884391, window best 882755 | NO-PROGRESS: repair_TNS best 882755 vs 884391 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 12.1 | last meaningful line 12.0 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 12.0 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 90.9 | last meaningful line 20.8 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | 4_1_cts | 14.1 | last meaningful line 1.8 h ago (7046/7046 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-4169429 | kv3_hub_Wi | 1_1_yosys_canonicalize | 0.0 | last meaningful line 0.0 h ago (381/381 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 5_2_route | 14.1 | last meaningful line 0.3 h ago (373/374 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | otc-4023442-18388 | 4023442 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-4023685-19270 | 4023685 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-4074619-15838 | 4074619 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-4077753-2501 | 4077753 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-4131994-30880 | 4131994 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-4139443-14737 | 4139443 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-3828701 | s2eco-dp_hd_lep0N | s2close.queue | 0.3 | last meaningful line 0.3 h ago (57/57 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-3826771 | s2eco-dp_kv3_pc_v1 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t26-1324665 | s2eco-dp_ot_s81sl_leaf__t26 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc10 | so_3367684_ff_86742 | so_3367684_ff_86742 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_3367684_tt_86742 | so_3367684_tt_86742 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-1243550 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | so_1289066_short_c586f069a7 | so_1289066_short_c586f069a7 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1419877 | dsdv_slice_lepe_nh_mus_C__t1 | 1_1_yosys_canonicalize | 1.1 | last meaningful line 0.3 h ago (133/133 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2ne-1437314 | kv3_pv_v2ne | 3_4_place_resized | 1.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | abstract_exact | 20.1 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_1_grt | 1.1 | last meaningful line 0.8 h ago (364/1381 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-1699828 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 0.6 | overflow best 0.5854 last 0.5854 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | kvpvtrim_pg_pv_v2 | kvpvtrim_pg_pv_v2 | pg_conn | 0.7 | last meaningful line 0.5 h ago (8/8 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-1989306-31125 | 1989306 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 5.1 | last meaningful line 5.0 h ago (14/14 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_hd_ctl-1886578 | s2eco-dp_hd_ctl | s2close.queue | 0.3 | last meaningful line 0.3 h ago (10/10 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t9-1288718 | dsdv_slice_c1x_C__t9 | 4_1_cts | 1.2 | last meaningful line 0.1 h ago (72/72 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-753816 | kv3_hg_v1p2 | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-2179123 | kv3_hg_v3 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (552/552 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-571020 | kv3_pc | 3_4_place_resized | 1.4 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-1265909 | kv3_pv_v1 | 5_2_route | 1.2 | last meaningful line 0.3 h ago (378/379 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2069175 | svc_lo_dsdv_svc_rs__t6 | 2_1_floorplan | 0.7 | repair_Viol best 4035 last 4035 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | kvlane_pg_pv_v6e | kvlane_pg_pv_v6e | pg_conn | 0.2 | last meaningful line 0.1 h ago (8/8 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | kvpvtrim_pg_pv_v2n | kvpvtrim_pg_pv_v2n | pg_conn | 0.6 | last meaningful line 0.5 h ago (8/8 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2157348-28328 | 2157348 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | otc-2764809-5614 | 2764809 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2765198-20484 | 2765198 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-527937 | s2eco-dp_kv3_pc_v1 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v5-1204500 | s2eco-dp_kv3_pv_v5 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-1847098 | s2eco-dp_kv3_pv_v8e | - | 5.2 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs-2906002 | s2eco-dp_svc_hi_dsdv_svc_rs__t3_rs | s2close.queue | 5.1 | last meaningful line 5.0 h ago (5/5 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc7 | so_2825053_ff_27453 | so_2825053_ff_27453 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_2825053_tt_27453 | so_2825053_tt_27453 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | so_444876_short_d4f94b1c70 | so_444876_short_d4f94b1c70 | scan | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | acl-1493100 | acl | s2close.queue | 1.4 | last meaningful line 1.3 h ago (71/71 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | 5_2_route | 7.8 | drt_violations best 106523 last 106523 rows 1 | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | abstract_exact | 16.6 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | s2close.queue | 17.2 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 10.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | abstract_exact | 18.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 5.8 | last meaningful line 3.5 h ago (303/1314 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc8 | ot-rb-1490612-0-digest | ot-rb-1490612-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1184160-26808 | 1184160 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1319658-15970 | 1319658 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | otc-2418895-17746 | 2418895 | s2close.queue | 0.8 | last meaningful line 0.7 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | otc-791289-14723 | 791289 | s2close.queue | 2.0 | last meaningful line 1.8 h ago (8/8 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-2918420 | s2eco-dp_ot_s81sl_leaf__t32 | - | 4.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_slw_su_c__cl19bb38ef-559074 | s2eco-dp_slw_su_c | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_1489908_ff_73972 | so_1489908_ff_73972 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (238/238 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_1489908_tt_73972 | so_1489908_tt_73972 | s2close.queue | 1.4 | last meaningful line 1.3 h ago (238/238 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_2016002_ff_9006 | so_2016002_ff_9006 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_2016002_tt_9006 | so_2016002_tt_9006 | s2close.queue | 1.0 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | so_3647981_short_e678189733 | so_3647981_short_e678189733 | abstract_exact | 0.5 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-bk_sel__t2-4143431 | bk_sel__t2 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-3194506 | dsdv_slice_iq_C__t1 | 2_1_floorplan | 1.1 | repair_Viol best 2635 last 2635 rows 216 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_hg_v1__r889141819-4142662 | kv3_hg_v1__r889141819 | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.1 h ago (550/550 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-2683958 | kv3_pc | 3_4_place_resized | 1.3 | repair_Remaining best 244663 last 244663 rows 3 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1n-599031 | kv3_pv_v1n | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2413729 | ot_s81sl_leaf__t56 | 5_2_route | 1.5 | last meaningful line 0.1 h ago (312/313 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-330301 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 2.6 | last meaningful line 0.5 h ago (71/71 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t2_att-466593 | svc_hi_dsdv_svc_rs__t2_att | 4_1_cts | 0.4 | last meaningful line 0.3 h ago (84/84 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | kvpvtrim_pg_pv_v6n | kvpvtrim_pg_pv_v6n | pg_conn | 0.5 | last meaningful line 0.3 h ago (8/8 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 1.5 | last meaningful line 1.5 h ago (203/203 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-2759344-31970 | 2759344 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-2997663-11353 | 2997663 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (10/10 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-855967-18743 | 855967 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-4020581 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 7.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-1829639 | s2eco-dp_ot_s81sl_leaf__t43 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068240 | s2eco-dp_ot_s81sl_leaf__t43 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t69-354782 | s2eco-dp_ot_s81sl_leaf__t69 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-3931279 | s2eco-dp_ot_s81sl_leaf__t73 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | so_3476318_ff_61030 | so_3476318_ff_61030 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (211/211 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_3476318_tt_61030 | so_3476318_tt_61030 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (211/211 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | so_806067_ff_59349 | so_806067_ff_59349 | sta | 0.2 | last meaningful line 0.0 h ago (923/923 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_806067_tt_59349 | so_806067_tt_59349 | sta | 0.2 | last meaningful line 0.0 h ago (495/495 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_918820_ff_51563 | so_918820_ff_51563 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_918820_tt_51563 | so_918820_tt_51563 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | acl-6975 | acl | s2close.queue | 0.4 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-188981 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.0 | last meaningful line 0.5 h ago (100/100 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-696417 | s2eco-dp_kv3_hg | - | 4.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-1751066 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | abstract_exact | 7.4 | last meaningful line 5.7 h ago (9/9 lines) | YOUNG: evidence 7.4 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | abstract_exact | 5.1 | last meaningful line 3.5 h ago (9/9 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1327152 | col_h10_r2__t1 | 5_2_route | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-1645195 | col_h9_r2__t1 | 5_1_grt | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | stage1 | 20.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 5_2_route | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 3_5_place_dp | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-855590-19156 | 855590 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 5.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 18.8 | drt_violations best 54 last 54 rows 50 | before-window best 86833, window best 54 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 14.0 | last meaningful line 9.8 h ago (99/99 lines) | PROGRESS: computing (1 cores), quiet 9.76 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_2_route | 10.3 | drt_violations best 5427 last 5427 rows 3 | before-window best 112414, window best 5427 | PROGRESS: drt_violations improved 95.2 % in window |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_2_route | 12.2 | drt_violations best 13014 last 13014 rows 2 | before-window best 112790, window best 13014 | PROGRESS: drt_violations improved 88.5 % in window |  |
| epyc14 | otc-1704307-28198 | 1704307 | drt | 8.2 | last meaningful line 0.4 h ago (511/511 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 7.1 | last meaningful line 7.0 h ago (10/10 lines) | PROGRESS: computing (1 cores), quiet 7.01 h < 12 h: silence is not a stall while the CPU w |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 22.9 | grt_hold_TNS best 283451 last 283451 rows 58 | before-window best 410156, window best 283451 | PROGRESS: grt_hold_TNS improved 30.9 % in window |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | abstract_exact | 24.7 | last meaningful line 2.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 22.9 | grt_hold_TNS best 724436 last 724436 rows 43 | before-window best 880729, window best 724436 | PROGRESS: grt_hold_TNS improved 17.7 % in window |  |
| epyc7 | otc-798948-20120 | 798948 | session | 6.8 | last meaningful line 0.0 h ago (1686/1686 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_2_route | 11.1 | drt_violations best 117916 last 117916 rows 1 | before-window best 117916, window best 117916 | PROGRESS: drt_violations: active iteration at 80529 < best completed total 117916 (in-iter |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 16.6 | drt_violations best 21 last 21 rows 52 | before-window best 99868, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 17.4 | drt_violations best 741 last 741 rows 4 | before-window best 99868, window best 741 | PROGRESS: drt_violations improved 99.3 % in window |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 17.4 | drt_violations best 125889 last 125889 rows 1 | before-window best 125889, window best 125889 | PROGRESS: drt_violations: active iteration at 39812 < best completed total 125889 (in-iter |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 14.6 | drt_violations best 84057 last 84057 rows 1 | before-window best 84057, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc9 | otc-1899944-27244 | 1899944 | route | 9.5 | last meaningful line 0.4 h ago (383/383 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 11.4 | last meaningful line 11.3 h ago (175/175 lines) | PROGRESS: computing (0.98 cores), quiet 11.25 h < 12 h: silence is not a stall while the C |  |
| epyc9 | otc-902751-25997 | 902751 | route | 10.0 | last meaningful line 0.4 h ago (363/363 lines) | PROGRESS: log still growing |  |
| epyc9 | otc-907127-16704 | 907127 | route | 10.0 | last meaningful line 0.4 h ago (494/494 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | s2close.queue | 39.7 | last meaningful line 9.0 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 9 h < 12 h: silence is not a stall while the CPU work |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 40.0 | last meaningful line 7.0 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7 h < 12 h: silence is not a stall while the CPU work |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | abstract_exact | 39.7 | last meaningful line 8.2 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 8.25 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 40.2 | last meaningful line 5.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-413085 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | abstract_exact | 8.5 | last meaningful line 7.2 h ago (9/9 lines) | PROGRESS: computing (1.9 cores), quiet 7.16 h < 12 h: silence is not a stall while the CPU |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
