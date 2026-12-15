# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 20:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 8, 'GRT-LABEL': 2, 'YOUNG': 43, 'NO-DATA': 12, 'KEEP': 7, 'PROGRESS': 14}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 17.7 | overflow best 0.218 last 0.4198 rows 1955 | before-window best 0.218, window best 0.2629 | NO-PROGRESS: overflow best 0.2629 vs 0.218 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-DEAD-TRIAGE decides |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 30.3 | last meaningful line 20.7 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | WOULD-CANCEL (report mode) |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 21.7 | last meaningful line 20.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 19.3 | last meaningful line 19.3 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 19.3 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 21.6 | last meaningful line 20.3 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 26.8 | last meaningful line 20.0 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 116.2 | last meaningful line 21.5 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.5 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-199692 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 2.2 | grt rounds 2 overflow 5:46959 -> 10:39413 | GRT-LABEL: DESIGN-FAIL: overflow 39413 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t3-2633665 | serdes__t3 | 5_1_grt | 1.9 | grt rounds 2 overflow 5:13071 -> 10:3498 | GRT-LABEL: DESIGN-FAIL: overflow 3498 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2973081 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 2.2 | last meaningful line 0.3 h ago (50/50 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wo-3455049 | kv3_hub_Wo | 5_2_route | 1.9 | last meaningful line 0.3 h ago (429/430 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-940212 | kv3_pv_v2ne | 3_3_place_gp | 0.5 | overflow best 0.4648 last 0.4648 rows 26 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kv3_pv_v4n-4174492 | kv3_pv_v4n | 3_3_place_gp | 1.3 | overflow best 0.3074 last 0.6658 rows 257 | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2933898 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 2.3 | last meaningful line 2.0 h ago (2463/3472 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t5-2482261 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 2.6 | last meaningful line 2.0 h ago (71/71 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 2.2 | overflow best 0.2979 last 0.2979 rows 202 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 2.3 | overflow best 0.2993 last 0.5118 rows 165 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2852456 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.3 | overflow best 0.2966 last 0.2985 rows 97 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-3927201 | dsdv_slice_c1x_C__t7 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t3-2955229 | reseat1_rs__t3 | 5_1_grt | 3.4 | last meaningful line 0.8 h ago (1485/2489 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | dpkit-reseat1_rs__t6-3641223 | reseat1_rs__t6 | 4_1_cts | 2.5 | last meaningful line 0.0 h ago (10708/10708 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-sle_ctl__cla4f6f12f-4041139 | sle_ctl | 5_2_route | 2.0 | drt_violations best 220388 last 220388 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3140912 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 3.1 | last meaningful line 0.0 h ago (126/126 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3821111 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 2.3 | last meaningful line 2.0 h ago (328/1335 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-3882966 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 2.2 | last meaningful line 1.8 h ago (1514/2521 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc13 | otc-1565530-29201 | 1565530 | winroute | 0.0 | last meaningful line 0.0 h ago (352/352 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t10-3409758 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 1.2 | overflow best 0.7356 last 0.7676 rows 45 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | modest_hermann | modest_hermann | stats_before | 2.1 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-3142996-31728 | 3142996 | stats_before | 1.7 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | prd-s2eco-slw_sc_v3_holdeco1214-4017077 | s2eco-slw_sc_v3_holdeco1214 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_4016839_ff_85546 | so_4016839_ff_85546 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_4016839_tt_85546 | so_4016839_tt_85546 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dens_lot4-3437409 | dens_lot4 | 3_5_place_dp | 2.5 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-2886626 | dsdv_slice_c1x_C__t8 | 1_2_yosys | 1.2 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3826364 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 2.4 | last meaningful line 1.0 h ago (56/56 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2785595 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 3.1 | last meaningful line 0.1 h ago (8640/8640 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-504147 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 2.1 | overflow best 0.2212 last 0.2212 rows 220 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-3990362 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 2.4 | last meaningful line 0.2 h ago (119/119 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-2712980-14592 | 2712980 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (8/8 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3673240-32387 | 3673240 | stats_before | 2.5 | last meaningful line 2.3 h ago (5/5 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-3824484-25186 | 3824484 | s2close.queue | 0.5 | last meaningful line 0.3 h ago (14/14 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | otc-3939629-16740 | 3939629 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 21.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-4065256 | dsdv_slice_c1x_C__t9 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-4060043 | kv3_pv_v5e | 5_2_route | 1.9 | last meaningful line 0.1 h ago (374/375 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-4056980 | kv3_pv_v6ne | 5_2_route | 1.9 | last meaningful line 0.3 h ago (381/382 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2816907-26805 | 2816907 | s2close.queue | 3.1 | last meaningful line 3.0 h ago (64/64 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v12-2816369 | s2eco-dp_kv3_pv_v12 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-2685041 | s2eco-dp_kv3_pv_v4 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-1157871 | kv3_pc | 5_2_route | 3.1 | last meaningful line 0.1 h ago (290/291 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | ot-rb-1287692-0-digest | ot-rb-1287692-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1615822-3849 | 1615822 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1615823-14 | 1615823 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (467/467 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2257183-6002 | 2257183 | s2close.queue | 5.1 | last meaningful line 5.0 h ago (29/29 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-752754 | s2eco-dp_ot_s81sl_leaf__t3 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-1884093 | dsdv_slice_c1x_C__t1 | 3_3_place_gp | 2.4 | overflow best 0.6844 last 0.8714 rows 4 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-2452969 | dsdv_slice_c3x_C__t1 | 3_4_place_resized | 2.0 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2678893 | ot_s81sl_leaf__t75 | 5_2_route | 1.8 | last meaningful line 0.2 h ago (315/316 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-612999 | s2eco-dp_kv3_hg_v1p6 | - | 6.8 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3898779-16568 | 3898779 | merged_38 | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 37.4 | grt_hold_TNS best 408218 last 408218 rows 125 | before-window best 578581, window best 408218 | PROGRESS: grt_hold_TNS improved 29.4 % in window |  |
| epyc14 | dpkit-kv3_pv_v5ne-2152340 | kv3_pv_v5ne | abstract_exact | 11.0 | last meaningful line 1.1 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | abstract_exact | 22.8 | last meaningful line 2.9 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 48.1 | grt_hold_TNS best 242650 last 242650 rows 88 | before-window best 318991, window best 242650 | PROGRESS: grt_hold_TNS improved 23.9 % in window |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 45.7 | grt_hold_TNS best 482849 last 482849 rows 61 | before-window best 559982, window best 482849 | PROGRESS: grt_hold_TNS improved 13.8 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
