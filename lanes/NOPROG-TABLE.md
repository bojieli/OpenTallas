# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 20:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'GRT-LABEL': 1, 'YOUNG': 45, 'NO-DATA': 10, 'KEEP': 7, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 18.0 | overflow best 0.218 last 0.4698 rows 1982 | before-window best 0.218, window best 0.2629 | NO-PROGRESS: overflow best 0.2629 vs 0.218 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DEAD-TRIAGE decides |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 30.6 | last meaningful line 20.8 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 20.8 h | WOULD-CANCEL (report mode) |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 21.9 | last meaningful line 20.4 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 19.6 | last meaningful line 19.5 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 19.5 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 21.8 | last meaningful line 20.4 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 27.0 | last meaningful line 20.0 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 116.4 | last meaningful line 21.5 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.5 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| intel2 | dpkit-serdes__t3-2633665 | serdes__t3 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:13071 -> 10:3498 | GRT-LABEL: DESIGN-FAIL: overflow 3498 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2973081 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 2.5 | last meaningful line 0.5 h ago (50/50 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wo-3455049 | kv3_hub_Wo | 5_2_route | 2.1 | last meaningful line 0.3 h ago (431/432 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-940212 | kv3_pv_v2ne | 3_3_place_gp | 0.8 | overflow best 0.3045 last 0.4949 rows 95 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4n-4174492 | kv3_pv_v4n | 3_3_place_gp | 1.6 | overflow best 0.3074 last 0.6724 rows 330 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2933898 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 2.5 | last meaningful line 2.3 h ago (2463/3472 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2482261 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.9 | last meaningful line 2.3 h ago (71/71 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 2.5 | overflow best 0.2979 last 0.3009 rows 239 | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 2.6 | overflow best 0.2993 last 0.7019 rows 184 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2852456 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.6 | overflow best 0.2966 last 0.471 rows 124 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-3927201 | dsdv_slice_c1x_C__t7 | 4_1_cts | 2.4 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t3-2955229 | reseat1_rs__t3 | 5_1_grt | 3.6 | last meaningful line 1.0 h ago (1485/2490 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t6-3641223 | reseat1_rs__t6 | 5_1_grt | 2.7 | last meaningful line 0.0 h ago (1415/1415 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-4041139 | sle_ctl | 5_2_route | 2.3 | drt_violations best 220388 last 220388 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3140912 | svc_hi_dsdv_svc_pvso_entry__t2 | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (117/117 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3821111 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 2.5 | last meaningful line 2.3 h ago (328/1335 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-3882966 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 2.5 | last meaningful line 2.0 h ago (1514/2521 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | otc-1767934-6006 | 1767934 | apply | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-3409758 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 1.4 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | modest_hermann | modest_hermann | stats_before | 2.3 | last meaningful line 2.3 h ago (5/5 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-3142996-31728 | 3142996 | stats_before | 1.9 | last meaningful line 1.8 h ago (5/5 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | prd-s2eco-slw_sc_v3_holdeco1214-4017077 | s2eco-slw_sc_v3_holdeco1214 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dens_lot4-3437409 | dens_lot4 | 3_5_place_dp | 2.8 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-2886626 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 1.5 | overflow best 0.8811 last 0.8889 rows 11 | YOUNG: stage 0.0 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3826364 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 2.7 | last meaningful line 1.3 h ago (56/56 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2785595 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 3.4 | last meaningful line 0.0 h ago (8679/8679 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-199692 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 2.5 | last meaningful line 1.5 h ago (1451/2457 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-3990362 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 2.6 | last meaningful line 0.5 h ago (119/119 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-2712980-14592 | 2712980 | s2close.queue | 1.6 | last meaningful line 1.5 h ago (8/8 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | otc-3673240-32387 | 3673240 | stats_before | 2.7 | last meaningful line 2.5 h ago (5/5 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-3824484-25186 | 3824484 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (14/14 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | prd-s2eco-ot_s81sl_leaf__t50_holdeco1214_r4-418239 | s2eco-ot_s81sl_leaf__t50_holdeco1214_r4 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 21.9 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-4065256 | dsdv_slice_c1x_C__t9 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (8052/8052 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-4060043 | kv3_pv_v5e | 5_2_route | 2.2 | last meaningful line 0.1 h ago (378/379 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-4056980 | kv3_pv_v6ne | 5_2_route | 2.2 | last meaningful line 0.2 h ago (385/386 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | otc-2816907-26805 | 2816907 | s2close.queue | 3.3 | last meaningful line 3.3 h ago (64/64 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-2816369 | s2eco-dp_kv3_pv_v12 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-2685041 | s2eco-dp_kv3_pv_v4 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc8 | so_4169798_ff_95407 | so_4169798_ff_95407 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (507/507 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_4169798_tt_95407 | so_4169798_tt_95407 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (507/507 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-1157871 | kv3_pc | 5_2_route | 3.3 | drt_violations best 57681 last 57681 rows 1 | YOUNG: stage 1.0 h < 1 h |  |
| epyc9 | ot-rb-1287692-1-seed.drc | ot-rb-1287692-1-seed.drc | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2257183-6002 | 2257183 | s2close.queue | 5.4 | last meaningful line 5.3 h ago (29/29 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-752754 | s2eco-dp_ot_s81sl_leaf__t3 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | so_1669979_ff_62632 | so_1669979_ff_62632 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (645/645 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_1669979_tt_62632 | so_1669979_tt_62632 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (645/645 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-1884093 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 2.7 | overflow best 0.6133 last 0.6987 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2452969 | dsdv_slice_c3x_C__t1 | 3_5_place_dp | 2.3 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2678893 | ot_s81sl_leaf__t75 | 5_2_route | 2.1 | last meaningful line 0.2 h ago (319/320 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-612999 | s2eco-dp_kv3_hg_v1p6 | - | 7.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3898779-16568 | 3898779 | shorts | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 37.7 | grt_hold_TNS best 401691 last 401691 rows 126 | before-window best 578581, window best 401691 | PROGRESS: grt_hold_TNS improved 30.6 % in window |  |
| epyc14 | dpkit-kv3_pv_v5ne-2152340 | kv3_pv_v5ne | abstract_exact | 11.3 | last meaningful line 1.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | abstract_exact | 23.1 | last meaningful line 3.1 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 48.4 | grt_hold_TNS best 239789 last 239789 rows 88 | before-window best 318991, window best 239789 | PROGRESS: grt_hold_TNS improved 24.8 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 45.9 | grt_hold_TNS best 480788 last 480788 rows 62 | before-window best 559982, window best 480788 | PROGRESS: grt_hold_TNS improved 14.1 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
