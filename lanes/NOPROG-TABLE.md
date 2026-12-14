# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 04:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'YOUNG': 39, 'NO-DATA': 22, 'KEEP': 8, 'PROGRESS': 21}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 39.4 | last meaningful line 21.4 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 21.4 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 14.6 | last meaningful line 14.5 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | WOULD-CANCEL (report mode) |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 21.6 | last meaningful line 19.8 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 20.9 | last meaningful line 19.8 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 100.4 | last meaningful line 21.0 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3534502 | dsdv_slice_c1x_C__t5 | 5_1_grt | 6.9 | last meaningful line 0.3 h ago (370/1374 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2691971 | kv3_pc_v1 | abstract_exact | 7.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-2874640 | kv3_pv_v4e | 5_2_route | 4.9 | drt_violations best 143 last 165 rows 20 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t3-791706 | ot_s81sl_leaf__t3 | 3_5_place_dp | 3.3 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kit-343691 | kit | 5_2_route | 1.7 | drt_violations best 36191 last 36191 rows 1 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | dpkit-kv3_hub_C-1537751 | kv3_hub_C | 5_2_route | 4.9 | last meaningful line 0.1 h ago (393/393 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-4126652 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 2.2 | last meaningful line 2.0 h ago (294/1311 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 2.0 | overflow best 0.3014 last 0.3634 rows 106 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | otc-1859951-28658 | 1859951 | winroute | 0.1 | last meaningful line 0.0 h ago (369/369 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-1357523 | s2eco-dp_kv3_pc_v1 | - | 4.7 |  | NO-DATA: no log found |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 5.9 | last meaningful line 5.8 h ago (5/5 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | otc-3187314-10672 | 3187314 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (12/12 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v5ne-1230283 | s2eco-dp_kv3_pv_v5ne | - | 3.3 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_2_route | 7.1 | last meaningful line 0.3 h ago (446/447 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v3-2069427 | kv3_hg_v3 | 5_1_grt | 2.2 | last meaningful line 1.8 h ago (422/1441 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc__cl5a95b461__r85c02c25c-3445227 | kv3_pc | 5_2_route | 1.1 | last meaningful line 0.1 h ago (290/291 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-694749 | kv3_pv_v8e | 5_2_route | 3.2 | drt_violations best 77426 last 77426 rows 1 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 5.9 | last meaningful line 5.8 h ago (5/5 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 1.8 | last meaningful line 1.8 h ago (5/5 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v12e-3164008 | s2eco-dp_kv3_pv_v12e | - | 3.8 |  | NO-DATA: no log found |  |
| epyc7 | so_3489546_short_17530e1d33 | so_3489546_short_17530e1d33 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | zen_mendel | zen_mendel | - | 5.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | s2close.queue | 20.6 | last meaningful line 2.0 h ago (4/4 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | abstract_exact | 26.9 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 3.6 | last meaningful line 3.5 h ago (18/18 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | otc-3434976-20784 | 3434976 | abstract_exact | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-3776021-27922 | 3776021 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | otc-4046968-12378 | 4046968 | apply | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-3898020 | s2eco-dp_kv3_pc_v1 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | s2close.queue | 4.3 | last meaningful line 4.3 h ago (1/1 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1650924 | s2eco-dp_kv3_pv_v6ne | - | 3.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-1784627 | s2eco-dp_ot_s81sl_leaf__t32 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t39-788479 | s2eco-dp_ot_s81sl_leaf__t39 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc8 | so_2990891_pg_328 | so_2990891_pg_328 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3378418_ff_74855 | so_3378418_ff_74855 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (313/313 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_3378418_tt_74855 | so_3378418_tt_74855 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (313/313 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_3879629_short_421e2cac45 | so_3879629_short_421e2cac45 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3144572 | kv3_pc | stage1_20261214_120050_3144572 | 1.1 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-4058976 | kv3_pc_v3 | 5_2_route | 6.7 | drt_violations best 92163 last 92163 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 5.8 | last meaningful line 5.8 h ago (5/5 lines) | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | otc-1909668-18843 | 1909668 | s2close.queue | 3.3 | last meaningful line 3.3 h ago (11/11 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc9 | otc-331337-7414 | 331337 | stage1_20261214_120050_3144572 | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3467154-22058 | 3467154 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-554979-22177 | 554979 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-1341872 | s2eco-dp_kv3_pc | stage1_20261214_120050_3144572 | 2.9 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3140611 | s2eco-dp_ot_s81sl_leaf__t3 | - | 6.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 17.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2578165 | s2eco-dp_ot_s81sl_leaf__t43 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-659644 | s2eco-dp_ot_s81sl_leaf__t43 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1943450 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 3.1 | last meaningful line 3.1 h ago (1/1 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-1195593 | s2eco-dp_ot_s81sl_leaf__t73 | - | 3.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-1086702 | s2eco-eng__t1 | route | 3.8 | last meaningful line 0.2 h ago (472/472 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-1753292 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-2582825 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 6.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-4142275 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 5.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | - | 4.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 5_2_route | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-375149 | s2eco-col_h9_r2__t1 | - | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 21.7 | grt_hold_TNS best 964124 last 964124 rows 67 | before-window best 1.27346e+06, window best 964124 | PROGRESS: grt_hold_TNS improved 24.3 % in window |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | abstract_exact | 19.8 | last meaningful line 2.1 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | abstract_exact | 21.7 | last meaningful line 2.1 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 5_2_route | 10.7 | drt_violations best 21 last 39 rows 43 | before-window best 120023, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_2_route | 10.6 | drt_violations best 795 last 883 rows 20 | before-window best 220388, window best 795 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 32.4 | repair_TNS best 134924 last 134924 rows 7 | before-window best 138254, window best 134924 | PROGRESS: repair_TNS improved 2.4 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 32.4 | grt_hold_TNS best 489612 last 489612 rows 65 | before-window best 638580, window best 489612 | PROGRESS: grt_hold_TNS improved 23.3 % in window |  |
| epyc8 | acl-1493100 | acl | s2close.queue | 10.9 | last meaningful line 10.8 h ago (71/71 lines) | PROGRESS: computing (1 cores), quiet 10.75 h < 12 h: silence is not a stall while the CPU  |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | abstract_exact | 26.7 | last meaningful line 4.5 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 19.6 | last meaningful line 0.0 h ago (912/912 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 29.9 | grt_hold_TNS best 676980 last 676980 rows 43 | before-window best 805082, window best 676980 | PROGRESS: grt_hold_TNS improved 15.9 % in window |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 11.0 | last meaningful line 11.0 h ago (203/203 lines) | PROGRESS: computing (1 cores), quiet 11 h < 12 h: silence is not a stall while the CPU wor |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
