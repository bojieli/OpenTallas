# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-15 05:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'YOUNG': 23, 'NO-DATA': 20, 'KEEP': 8, 'PROGRESS': 18}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-2994929 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 10.7 | overflow best 0.217 last 0.4449 rows 1645 | before-window best 0.217, window best 0.3546 | NO-PROGRESS: overflow best 0.3546 vs 0.217 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-DSDV-LANE decid |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 30.2 | last meaningful line 22.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 22.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 27.8 | last meaningful line 20.4 h ago (18/18 lines) | NO-PROGRESS: no new non-iteration log line for 20.4 h | REPORT-ONLY: lane-own kit (AUTO-CLOSE decides; nev |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 30.1 | last meaningful line 22.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 22.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 35.3 | last meaningful line 20.1 h ago (203/203 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-2973081 | dsdv_slice_c1x_C__t5 | 5_1_grt | 10.7 | last meaningful line 1.5 h ago (370/1378 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wo-3455049 | kv3_hub_Wo | abstract_exact | 10.4 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1n-3121757 | kv3_pv_v1n | 3_3_place_gp | 4.8 | overflow best 0.1134 last 0.1409 rows 729 | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v2ne-2561944 | kv3_pv_v2ne | 4_1_cts | 1.9 | last meaningful line 0.1 h ago (8848/8848 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4n-2308574 | kv3_pv_v4n | 5_1_grt | 2.1 | last meaningful line 1.5 h ago (286/1293 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-2838480 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | prd-s2eco-slw_sc_v1__cl63e5a7a2_holdeco1214_r4-4018168 | s2eco-slw_sc_v1 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-slw_sc_v3_holdeco1214_r4-3786861 | s2eco-slw_sc_v3_holdeco1214_r4 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-dens_lot4-3437409 | dens_lot4 | 5_1_grt | 11.0 | last meaningful line 0.0 h ago (1323/1323 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_kv512_C__t1-3826364 | dsdv_slice_kv512_C__t1 | 5_1_grt | 10.9 | last meaningful line 3.0 h ago (337/1347 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-658455 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 0.4 | last meaningful line 0.0 h ago (146/146 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3134848 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 1.7 | overflow best 0.2075 last 0.2075 rows 193 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-3089482 | svc_lo_dsdv_svc_rs__t4 | 3_3_place_gp | 1.8 | overflow best 0.3185 last 0.3185 rows 41 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | prd-s2eco-dp_kv3_hg_v1p2-2068649 | s2eco-dp_kv3_hg_v1p2 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v8e-2130975 | s2eco-dp_kv3_pv_v8e | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | zen_mendel | zen_mendel | - | 30.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v6ne-4056980 | kv3_pv_v6ne | s2close.queue | 10.4 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc8 | otc-3750223-20254 | 3750223 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-3851748-14039 | 3851748 | abstract_exact | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-4131535-25613 | 4131535 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-2822105 | s2eco-dp_kv3_pv_v4 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc8 | so_16606_ff_40098 | so_16606_ff_40098 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_16606_tt_40098 | so_16606_tt_40098 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kv3_pc__cl5a95b461__r882954158-3293990 | kv3_pc | abstract_exact | 3.0 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | ot-rb-646726-0-digest | ot-rb-646726-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | otc-695330-21091 | 695330 | abstract_exact | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-2255374 | s2eco-dp_ot_s81sl_leaf__t56 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc9 | so_1011487_ff_22619 | so_1011487_ff_22619 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (858/858 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1011487_tt_22619 | so_1011487_tt_22619 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (858/858 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | so_1056716_ff_75682 | so_1056716_ff_75682 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_1056716_tt_75682 | so_1056716_tt_75682 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | blissful_leavitt | blissful_leavitt | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | competent_mestorf | competent_mestorf | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t1-1884093 | dsdv_slice_c1x_C__t1 | 5_1_grt | 10.9 | last meaningful line 2.8 h ago (287/1296 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-2633665 | serdes__t3 | 5_2_route | 10.4 | drt_violations best 96720 last 96720 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-612999 | s2eco-dp_kv3_hg_v1p6 | - | 6.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-606511 | s2eco-dp_ot_s81sl_leaf__t75 | - | 2.3 |  | NO-DATA: no log found |  |
| intel2 | sweet_robinson | sweet_robinson | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-308662-27039 | 308662 | merged.clip | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-1156992-11100 | 1156992 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-2825911 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 10.8 | overflow best 0.2268 last 0.4579 rows 1273 | before-window best 0.2969, window best 0.2268 | PROGRESS: overflow improved 23.6 % in window |  |
| epyc14 | modest_hermann | modest_hermann | stats_before | 10.6 | last meaningful line 10.5 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 10.52 h < 12 h: silence is not a stall while the CPU  |  |
| epyc14 | otc-3142996-31728 | 3142996 | stats_before | 10.2 | last meaningful line 10.0 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 10.03 h < 12 h: silence is not a stall while the CPU  |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-3990362 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 10.9 | last meaningful line 0.0 h ago (17822/17822 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 56.6 | grt_hold_TNS best 150430 last 150430 rows 99 | before-window best 220003, window best 150430 | PROGRESS: grt_hold_TNS improved 31.6 % in window |  |
| epyc7 | otc-3673240-32387 | 3673240 | stats_before | 11.0 | last meaningful line 10.8 h ago (5/5 lines) | PROGRESS: computing (1 cores), quiet 10.79 h < 12 h: silence is not a stall while the CPU  |  |
| epyc8 | dpkit-kv3_pv_v5e-4060043 | kv3_pv_v5e | abstract_exact | 10.4 | last meaningful line 2.5 h ago (5/5 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 54.2 | grt_hold_TNS best 384708 last 384708 rows 71 | before-window best 461082, window best 384708 | PROGRESS: grt_hold_TNS improved 16.6 % in window |  |
| epyc8 | otc-2816907-26805 | 2816907 | s2close.queue | 11.6 | last meaningful line 11.5 h ago (64/64 lines) | PROGRESS: computing (1 cores), quiet 11.5 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
