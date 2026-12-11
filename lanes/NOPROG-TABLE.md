# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-11 09:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'YOUNG': 50, 'NO-DATA': 40, 'KEEP': 45, 'PROGRESS': 10, 'PAUSED': 100}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-bk_sel__t2-2757974 | bk_sel__t2 | 5_2_route | 16.8 | drt_violations best 551 last 843 rows 23 | before-window best 551, window best 843 | NO-PROGRESS: drt_violations best 843 vs 551 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-1450585 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 44.7 | overflow best 0.2497 last 0.3594 rows 14250 | before-window best 0.2497, window best 0.3395 | NO-PROGRESS: overflow best 0.3395 vs 0.2497 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-DSDV decides; |
| epyc9 | otc-4100372-5029 | 4100372 | s2close.queue | 19.9 | last meaningful line 18.7 h ago (6/6 lines) | NO-PROGRESS: no new non-iteration log line for 18.7 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| intel2 | dpkit-ot_s81sl_leaf__t32-1820624 | ot_s81sl_leaf__t32 | 3_3_place_gp | 7.6 | overflow best 0.2992 last 0.5015 rows 1172 | before-window best 0.3028, window best 0.2992 | NO-PROGRESS: overflow best 0.2992 vs 0.3028 before window: < 2 % in 6 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-cbf_q00__cl1b5a6458-3634318 | cbf_q00 | 5_2_route | 1.8 | last meaningful line 0.0 h ago (133/133 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-cbf_q00__cl870de686-4139942 | cbf_q00 | 5_1_grt | 1.4 | last meaningful line 0.2 h ago (264/1271 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-2785580 | kv3_pc_v1 | 5_2_route | 2.5 | last meaningful line 0.1 h ago (293/294 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t62-1884132 | ot_s81sl_leaf__t62 | 5_1_grt | 3.2 | last meaningful line 0.8 h ago (278/1288 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-slw_st_a_v2__cl9f076a5c-2699934 | slw_st_a_v2 | 5_2_route | 2.6 | drt_violations best 3521 last 3521 rows 2 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-1367132-390 | 1367132 | s2close.queue | 3.6 | last meaningful line 3.5 h ago (106/106 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | otc-2380330-362 | 2380330 | s2close.queue | 2.8 | last meaningful line 2.8 h ago (14/14 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_cbn_q00__cl622f65d2-617024 | s2eco-dp_cbn_q00 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-2510840 | s2eco-dp_hd_lep0N | - | 2.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc__cl254f2e73__r872e39b5a-1507838 | s2eco-dp_kv3_pc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-3289760 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t71-3472770 | s2eco-dp_ot_s81sl_leaf__t71 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2688439_pg_76726 | so_2688439_pg_76726 | pg_check | 1.7 | last meaningful line 0.2 h ago (73/73 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | so_964603_short_69056ac534 | so_964603_short_69056ac534 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | cm_armB_merge | cm_armB_merge | route | 1.2 | last meaningful line 1.0 h ago (73/74 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | colcredit_merge | colcredit_merge | - | 20.8 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631-117385 | sle_hc0 | abstract_exact | 10.0 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 4_1_cts | 1.9 | last meaningful line 0.2 h ago (7157/7157 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | dpkit-slw_su_c__cl92142dac-979529 | slw_su_c | 5_2_route | 2.2 | last meaningful line 0.1 h ago (294/295 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 13.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3405603-12941 | 3405603 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3439231-22938 | 3439231 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3451903-20250 | 3451903 | short | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3459025-6814 | 3459025 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-978029-25717 | 978029 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_sle_stm_v1__clbe630b9c-850523 | s2eco-dp_sle_stm_v1 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_slw_hc1__cl68f9248e__cle683a076-846000 | s2eco-dp_slw_hc1 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_2865435_short_6db2930410 | so_2865435_short_6db2930410 | abstract_exact | 0.2 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-1282174 | cbf_q00_s2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (6705/6705 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-603553 | kv3_pc_v1 | 5_2_route | 4.1 | drt_violations best 69176 last 69176 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-1753885 | kv3_pc_v1 | 5_2_route | 5.0 | drt_violations best 74476 last 74476 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-3180485 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 8.0 | last meaningful line 3.8 h ago (1487/2494 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t1-2239236 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 4.8 | overflow best 0.2976 last 0.3455 rows 184 | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-2662753 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 7.0 | last meaningful line 0.3 h ago (152/152 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | otc-1511327-13447 | 1511327 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1672682-21289 | 1672682 | run | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1772741-1740 | 1772741 | stage1 | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1782887-31019 | 1782887 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_1670435_ff_32962 | so_1670435_ff_32962 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (137/137 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_1670435_tt_32962 | so_1670435_tt_32962 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (137/137 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbn_q01__clab6e67f2-2321131 | cbn_q01 | 5_3_fillcell | 6.2 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-glue-3326580 | glue | 6_report | 6.7 | last meaningful line 0.1 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hub_Wi-3444777 | kv3_hub_Wi | 5_1_grt | 1.9 | last meaningful line 1.3 h ago (384/1399 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12e-2456300 | kv3_pv_v12e | 3_3_place_gp | 2.1 | overflow best 0.0988 last 0.0988 rows 40 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v4ne-1970964 | kv3_pv_v4ne | 3_4_place_resized | 2.2 | last meaningful line 0.3 h ago (397/397 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-751158 | slw_su_c | 5_2_route | 7.5 | last meaningful line 0.0 h ago (285/285 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2903047-32614 | 2903047 | extract | 0.5 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-3735207-29142 | 3735207 | - | 8.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-693559-21998 | 693559 | extract | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-733255-25923 | 733255 | qwen_compute.t.slw_sc_v1__cl64543eaf__cl5e017c6f | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-751738-12575 | 751738 | extract | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v7-3233560 | s2eco-dp_kv3_hgi_v7 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12e-3361433 | s2eco-dp_kv3_pv_v12e | - | 1.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_sle_st_a_v2__pv30dda31f__pv88773f93-1838001 | s2eco-dp_sle_st_a_v2 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc8 | so_4151228_ff_94403 | so_4151228_ff_94403 | sta | 0.3 | last meaningful line 0.0 h ago (855/855 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_4151228_tt_94403 | so_4151228_tt_94403 | sta | 0.3 | last meaningful line 0.0 h ago (870/870 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_654235_ff_79782 | so_654235_ff_79782 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_654235_tt_79782 | so_654235_tt_79782 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | acl-2761694 | acl | s2close.queue | 0.7 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_e-229487 | hd_host_e | abstract_exact | 3.7 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2601628 | hd_lep0N | 5_2_route | 8.7 | drt_violations best 93 last 105 rows 29 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | otc-1922091-27018 | 1922091 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (8/8 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | otc-3050464-192 | 3050464 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-3253007-2191 | 3253007 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-3287582-24454 | 3287582 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3397475-16209 | 3397475 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3509265-32764 | 3509265 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3611039-14875 | 3611039 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3617532-8090 | 3617532 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3712536-17920 | 3712536 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-4026565-8309 | 4026565 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t10-829236 | s2eco-dp_ot_s81sl_leaf__t10 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t14-298065 | s2eco-dp_ot_s81sl_leaf__t14 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t53__cl958451dd-3552385 | s2eco-dp_ot_s81sl_leaf__t53 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | so_3021843_ff_77724 | so_3021843_ff_77724 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_3021843_tt_77724 | so_3021843_tt_77724 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_3570987_ff_81609 | so_3570987_ff_81609 | abstract_exact | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_3570987_tt_81609 | so_3570987_tt_81609 | abstract_exact | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-2821354 | sle_hc2 | 4_1_cts | 6.0 | last meaningful line 0.0 h ago (5829/5829 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel2 | dpkit-sle_st_a_v2__pv4242de79-1507622 | sle_st_a_v2 | 5_2_route | 3.2 | drt_violations best 50528 last 50528 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_cbf_q00_s2-3985196 | s2eco-dp_cbf_q00_s2 | - | 6.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-532589 | s2eco-dp_ot_s81sl_leaf__t15 | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_sle_st_a_v2__pv4242de79-3359536 | s2eco-dp_sle_st_a_v2 | s2close.queue | 2.1 | last meaningful line 2.0 h ago (7/7 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_slw_st_a_v2__cl9f076a5c-1421379 | s2eco-dp_slw_st_a_v2 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_slw_st_a_v2__clf4365a62-3434132 | s2eco-dp_slw_st_a_v2 | s2close.queue | 2.1 | last meaningful line 2.0 h ago (7/7 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1338766 | col_h9_r0_p1__t1 | 5_2_route | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3022443 | col_h9_r0_p2__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-1530849 | col_h9_r0_p3__t1 | 5_2_route | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-3068463 | col_h9_r0_p3__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4108910d-3374186 | col_h9_r1__t1 | 5_2_route | 6.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pva2e3974f-3850930 | col_h9_r0_p1__t1 | stage1 | 15.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-812448-24910 | 812448 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3474610-28626 | 3474610 | winroute | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3915690-29153 | 3915690 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-3948302-1815 | 3948302 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | s81pgrepair_short1 | s81pgrepair_short1 | short | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1401139 | col_h9_r0_p1__t1 | 5_1_grt | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-446673 | col_h9_r0_p2__t1 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvb22875c0-1408669 | col_h9_r0_p5__t1 | abstract_exact | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2417575_short_91398b3a0b | so_2417575_short_91398b3a0b | abstract_exact | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_3044054_ff_36519 | so_3044054_ff_36519 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_3044054_tt_36519 | so_3044054_tt_36519 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-cbn_q01__cld9ff4c40-3914614 | cbn_q01 | 5_1_grt | 1.6 | grt_overflow best 0 last 9 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-921003 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 10.8 | last meaningful line 5.8 h ago (1487/2496 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-cbn_q00__cld7bf7197-2991227 | cbn_q00 | 5_2_route | 11.0 | drt_violations best 0 last 0 rows 17 | PROGRESS: drt_violations reached 0 |  |
| epyc14 | dpkit-sle_su_l1__cl5ea486db-1829650 | sle_su_l1 | 5_2_route | 5.5 | drt_violations best 0 last 0 rows 8 | PROGRESS: drt_violations reached 0 |  |
| epyc14 | otc-3431259-26584 | 3431259 | s2close.queue | 10.7 | last meaningful line 10.5 h ago (6/6 lines) | PROGRESS: computing (1 cores), quiet 10.54 h < 12 h: silence is not a stall while the CPU  |  |
| epyc9 | otc-3536288-21394 | 3536288 | s2close.queue | 8.0 | last meaningful line 7.8 h ago (11/11 lines) | PROGRESS: computing (0.95 cores), quiet 7.77 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | otc-3642946-32562 | 3642946 | s2close.queue | 7.9 | last meaningful line 7.8 h ago (9/9 lines) | PROGRESS: computing (0.95 cores), quiet 7.76 h < 12 h: silence is not a stall while the CP |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-467541 | ot_s81sl_leaf__t75 | 3_3_place_gp | 11.6 | overflow best 0.2163 last 0.3444 rows 1372 | before-window best 0.2983, window best 0.2163 | PROGRESS: overflow improved 27.5 % in window |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-1768461 | ot_s81sl_leaf__t8 | 3_3_place_gp | 7.6 | overflow best 0.2998 last 0.5034 rows 830 | before-window best 0.3194, window best 0.2998 | PROGRESS: overflow improved 6.1 % in window |  |
| intel2 | otc-3165698-11150 | 3165698 | s2close.queue | 10.8 | last meaningful line 10.8 h ago (104/104 lines) | PROGRESS: computing (1 cores), quiet 10.75 h < 12 h: silence is not a stall while the CPU  |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 12.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-239507 | kv3_pc_v1 | 4_1_cts | 20.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-239353 | kv3_pc_v1 | 4_1_cts | 20.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-239488 | kv3_pc_v1 | 4_1_cts | 20.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 32.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-1695199 | s2eco-dp_ot_s81sl_leaf__t16 | - | 15.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2843311 | s2eco-dp_ot_s81sl_leaf__t24 | - | 18.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbf_q01-1439062 | cbf_q01 | 5_2_route | 9.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q00__cl622f65d2-1309062 | cbn_q00 | 5_1_grt | 6.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-cbn_q00__cld7bf7197-1301317 | cbn_q00 | 5_2_route | 9.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbn_q01__cldd6ea846-914540 | cbn_q01 | 5_2_route | 9.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1181265 | cbn_q11 | 5_2_route | 9.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-cbx_q10__cl89936551_h-3577833 | cbx_q10 | 5_2_route | 3.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-2283372 | kv3_pc | 4_1_cts | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc__cl5a95b461__r882954158-2283358 | kv3_pc | 4_1_cts | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-2199075 | kv3_pc_v1 | 4_1_cts | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2199073 | kv3_pc_v1 | 4_1_cts | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-1668498 | kv3_pc_v1 | 4_1_cts | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2199097 | kv3_pc_v1 | 4_1_cts | 19.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1668544 | kv3_pc_v1 | 4_1_cts | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-1668514 | kv3_pc_v1 | 4_1_cts | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl67389ecd-3203542 | sle_st_a_v1 | 5_2_route | 7.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-sle_st_a_v1__cl989804f6__cl18eece69-913871 | sle_st_a_v1 | 5_2_route | 9.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-3596639 | sle_st_a_v2 | 5_2_route | 3.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1434235 | slw_fe_v2 | 5_2_route | 9.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_hc2__cla3497502__cl16607c7a-2310061 | slw_hc2 | 5_2_route | 8.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-slw_st_a_v1__clb036e152-640706 | slw_st_a_v1 | abstract_exact | 9.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-tt_ctlm-3686254 | tt_ctlm | 5_2_route | 7.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1236199-31539 | 1236199 | s2close.queue | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1310466-6029 | 1310466 | s2close.queue | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-164999-16684 | 164999 | s2close.queue | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_io_cor_v1-2235397 | s2eco-dp_kv3_io_cor_v1 | - | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_io_ft-3958415 | s2eco-dp_kv3_io_ft | s2close.queue | 7.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_io_ft_v1-3959856 | s2eco-dp_kv3_io_ft_v1 | s2close.queue | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | prd-s2eco-dp_kv3_sys_SD-952230 | s2eco-dp_kv3_sys_SD | - | 2.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_kv3_sys_SD_v1-3083985 | s2eco-dp_kv3_sys_SD_v1 | - | 4.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_slw_su_l1__cla2a78701-2202324 | s2eco-dp_slw_su_l1 | - | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | so_2420095_short_868d57c8a3 | so_2420095_short_868d57c8a3 | scan | 14.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | ta_baseline | ta_baseline | diag | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | ta_free_m8 | ta_free_m8 | diag | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2-4131508 | kv3_pv_v2 | 3_5_place_dp | 8.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v2n-3928077 | kv3_pv_v2n | 3_5_place_dp | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-kv3_pv_v7e-4132552 | kv3_pv_v7e | 4_1_cts | 8.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | - | 77.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | - | 76.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t72-3232359 | ot_s81sl_leaf__t72 | 2_3_floorplan_tapcell | 14.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1205264-3956 | 1205264 | session | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1953807-21488 | 1953807 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_kv3_hroot-2119610 | s2eco-dp_kv3_hroot | - | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3399657 | s2eco-dp_kv3_pc_v1 | - | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t13-3203219 | s2eco-dp_ot_s81sl_leaf__t13 | - | 21.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t23-2974282 | s2eco-dp_ot_s81sl_leaf__t23 | - | 4.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t68-2094298 | s2eco-dp_ot_s81sl_leaf__t68 | - | 22.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | prd-s2eco-dp_ot_s81sl_leaf__t71-2326781 | s2eco-dp_ot_s81sl_leaf__t71 | - | 22.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | port_bind | 34.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2819900-26602 | 2819900 | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 34.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_hgi_v6-2259629 | s2eco-dp_kv3_hgi_v6 | - | 15.2 |  | PAUSED: container cgroup is frozen |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t11-3629212 | s2eco-dp_ot_s81sl_leaf__t11 | - | 18.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t17-2117436 | s2eco-dp_ot_s81sl_leaf__t17 | s2close.queue | 9.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-918624 | s2eco-dp_ot_s81sl_leaf__t51 | s2close.queue | 15.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t58-3080183 | s2eco-dp_ot_s81sl_leaf__t58 | - | 17.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_slw_hc3__clccfc3e6b__pv39aac7a1-4187072 | s2eco-dp_slw_hc3 | - | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv07945c1e-872733 | col_h10_r0_p4__t1 | 6_report | 10.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-871758 | col_h9_r0_p2__t1 | 5_2_route | 10.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | 6_report | 8.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-815425 | col_h9_r1__t1 | 5_2_route | 6.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v6n-3807060 | kv3_pv_v6n | 3_5_place_dp | 20.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v7-2584779 | kv3_pv_v7 | 4_1_cts | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pv_v8e-2585523 | kv3_pv_v8e | 3_5_place_dp | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-kv3_pve-2534434 | kv3_pve | 4_1_cts | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 11.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-613787-13732 | 613787 | - | 19.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-855876-22036 | 855876 | - | 19.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 33.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_hd_host_e-2370190 | s2eco-dp_hd_host_e | s2close.queue | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-2656811 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t10-1490138 | s2eco-dp_ot_s81sl_leaf__t10 | - | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t21-1578928 | s2eco-dp_ot_s81sl_leaf__t21 | - | 14.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t37-2556637 | s2eco-dp_ot_s81sl_leaf__t37 | - | 21.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-137387 | s2eco-dp_ot_s81sl_leaf__t43 | - | 19.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2068379 | s2eco-dp_ot_s81sl_leaf__t43 | - | 15.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-147955 | s2eco-dp_ot_s81sl_leaf__t56 | - | 17.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | 5_1_grt | 53.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2635922-18843 | 2635922 | - | 49.5 |  | PAUSED: Docker reports the container paused |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
