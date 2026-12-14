# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 03:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 43, 'NO-DATA': 32, 'KEEP': 13, 'PROGRESS': 22}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 37.9 | last meaningful line 21.3 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 21.3 h | WOULD-CANCEL (report mode) |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 13.1 | last meaningful line 13.0 h ago (14/14 lines) | NO-PROGRESS: no new non-iteration log line for 13.0 h | WOULD-CANCEL (report mode) |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 20.1 | last meaningful line 19.8 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 19.8 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 19.4 | last meaningful line 19.3 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 19.3 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 98.9 | last meaningful line 21.0 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 21.0 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc7 | dpkit-kv3_hg_v3-2069427 | kv3_hg_v3 | 5_1_grt | 0.7 | grt rounds 2 overflow 5:42042 -> 10:4327 | GRT-LABEL: DESIGN-FAIL: overflow 4327 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3534502 | dsdv_slice_c1x_C__t5 | 4_1_cts | 5.4 | last meaningful line 2.3 h ago (7045/7045 lines) | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-1037952 | kv3_hub_Wi | 5_1_grt | 1.6 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2691971 | kv3_pc_v1 | 5_2_route | 5.6 | drt_violations best 229376 last 229376 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-2874640 | kv3_pv_v4e | 5_2_route | 3.4 | drt_violations best 89049 last 89049 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t3-791706 | ot_s81sl_leaf__t3 | 3_3_place_gp | 1.8 | overflow best 0.298 last 0.6002 rows 402 | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-1081154-28485 | 1081154 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-kit-343691 | kit | 3_3_place_gp | 0.2 | last meaningful line 0.1 h ago (141/141 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-kv3_hub_C-1537751 | kv3_hub_C | 5_1_grt | 3.4 | last meaningful line 1.3 h ago (1547/1553 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1264496 | kv3_pv_v4ne | 3_5_place_dp | 3.7 | last meaningful line 2.3 h ago (78/78 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-4126652 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 0.7 | last meaningful line 0.5 h ago (294/1301 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-139398 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (652/652 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-559215-15737 | 559215 | winroute | 0.1 | last meaningful line 0.0 h ago (518/518 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-1357523 | s2eco-dp_kv3_pc_v1 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc13 | s81lane-arm1-h0 | s81lane-arm1-h0 | otrun_h0 | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | s81lane-arm1-h1 | s81lane-arm1-h1 | otrun_h0 | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | sad_nash | sad_nash | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | stoic_bhaskara | stoic_bhaskara | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | abstract_exact | 18.3 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | abstract_exact | 20.2 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 5_2_route | 9.2 | drt_violations best 120023 last 120023 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 4.4 | last meaningful line 4.3 h ago (5/5 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-2671337-14159 | 2671337 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_kv3_pv_v5ne-1230283 | s2eco-dp_kv3_pv_v5ne | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-2370339 | s2eco-dp_ot_s81sl_leaf__t44 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_2_route | 5.6 | last meaningful line 0.1 h ago (435/435 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-2225453 | kv3_pv_v5 | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (362/376 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-694749 | kv3_pv_v8e | 5_2_route | 1.7 | last meaningful line 0.1 h ago (379/380 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 4.4 | last meaningful line 4.3 h ago (5/5 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc7 | otc-2534959-25040 | 2534959 | stats_before | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3168575-31624 | 3168575 | stats_before | 4.8 | last meaningful line 4.8 h ago (5/5 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | otc-438419-3621 | 438419 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v12e-3164008 | s2eco-dp_kv3_pv_v12e | - | 2.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-3319869 | s2eco-dp_kv3_pve | - | 2.8 |  | NO-DATA: no log found |  |
| epyc7 | so_2234388_short_902c797afb | so_2234388_short_902c797afb | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | zen_mendel | zen_mendel | - | 4.4 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | abstract_exact | 19.1 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | abstract_exact | 25.4 | last meaningful line 2.5 h ago (7/7 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | otc-1386022-22017 | 1386022 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-1965461-15275 | 1965461 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (3/3 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-2191220-17376 | 2191220 | apply | 0.2 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2907672-25723 | 2907672 | s2close.queue | 2.1 | last meaningful line 2.0 h ago (18/18 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-100263 | s2eco-dp_kv3_pv | s2close.queue | 4.3 | last meaningful line 4.3 h ago (1/1 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1650924 | s2eco-dp_kv3_pv_v6ne | - | 2.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-1784627 | s2eco-dp_ot_s81sl_leaf__t32 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t39-788479 | s2eco-dp_ot_s81sl_leaf__t39 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc8 | so_1554728_ff_62710 | so_1554728_ff_62710 | abstract_exact | 0.7 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_1554728_tt_62710 | so_1554728_tt_62710 | abstract_exact | 0.7 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | so_2400422_ff_30646 | so_2400422_ff_30646 | s2close.queue | 1.4 | last meaningful line 1.2 h ago (298/298 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | so_3069116_ff_73105 | so_3069116_ff_73105 | abstract_exact | 2.9 | last meaningful line 2.1 h ago (7/7 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | so_3069116_tt_73105 | so_3069116_tt_73105 | abstract_exact | 2.9 | last meaningful line 2.1 h ago (7/7 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-4058976 | kv3_pc_v3 | 5_2_route | 5.2 | last meaningful line 0.3 h ago (369/370 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 4.3 | last meaningful line 4.3 h ago (5/5 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-1909668-18843 | 1909668 | s2close.queue | 1.8 | last meaningful line 1.8 h ago (11/11 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-2384611-4123 | 2384611 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-3713370-11676 | 3713370 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-3569067 | s2eco-dp_hd_lep0N | - | 5.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_kv3_pc__cl5a95b461__r882954158-1341872 | s2eco-dp_kv3_pc | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-2993675 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3140611 | s2eco-dp_ot_s81sl_leaf__t3 | - | 4.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 15.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-2578165 | s2eco-dp_ot_s81sl_leaf__t43 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-659644 | s2eco-dp_ot_s81sl_leaf__t43 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1943450 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 1.6 | last meaningful line 1.6 h ago (1/1 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-1195593 | s2eco-dp_ot_s81sl_leaf__t73 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-1086702 | s2eco-eng__t1 | route | 2.3 | last meaningful line 0.2 h ago (458/458 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-102287 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 5.8 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-2582825 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 4.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-4142275 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 4.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | - | 2.7 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-480597-28010 | 480597 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-604136-27316 | 604136 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2721578-11637 | 2721578 | stage1y.ot | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1898466-10613 | 1898466 | - | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-1976343-16263 | 1976343 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-375149 | s2eco-col_h9_r2__t1 | - | 4.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 20.2 | grt_hold_TNS best 1.02884e+06 last 1.02884e+06 rows 61 | before-window best 1.38606e+06, window best 1.02884e+06 | PROGRESS: grt_hold_TNS improved 25.8 % in window |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_2_route | 9.1 | drt_violations best 803 last 803 rows 16 | before-window best 220388, window best 803 | PROGRESS: drt_violations improved 99.6 % in window |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 30.9 | grt_hold_TNS best 159119 last 159119 rows 73 | before-window best 252586, window best 159119 | PROGRESS: grt_hold_TNS improved 37.0 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 30.9 | grt_hold_TNS best 526613 last 526613 rows 61 | before-window best 683524, window best 526613 | PROGRESS: grt_hold_TNS improved 23.0 % in window |  |
| epyc8 | acl-1493100 | acl | s2close.queue | 9.4 | last meaningful line 9.3 h ago (71/71 lines) | PROGRESS: computing (0.99 cores), quiet 9.25 h < 12 h: silence is not a stall while the CP |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | abstract_exact | 24.6 | last meaningful line 4.0 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | abstract_exact | 25.2 | last meaningful line 3.0 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 18.1 | last meaningful line 0.0 h ago (814/814 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 28.4 | grt_hold_TNS best 707916 last 707916 rows 40 | before-window best 847227, window best 707916 | PROGRESS: grt_hold_TNS improved 16.4 % in window |  |
| epyc9 | dpkit-kv3_pv_v1n-599031 | kv3_pv_v1n | 5_1_grt | 8.3 | last meaningful line 5.3 h ago (409/1428 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-330301 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 10.6 | last meaningful line 8.5 h ago (71/71 lines) | PROGRESS: computing (1 cores), quiet 8.53 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 9.5 | last meaningful line 9.5 h ago (203/203 lines) | PROGRESS: computing (1 cores), quiet 9.5 h < 12 h: silence is not a stall while the CPU wo |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-752532 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 8.0 | last meaningful line 7.2 h ago (1289/2308 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
