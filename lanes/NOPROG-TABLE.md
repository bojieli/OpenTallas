# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-14 01:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'DRT-BOX-STALL': 1, 'NO-PROGRESS': 7, 'GRT-LABEL': 1, 'YOUNG': 61, 'NO-DATA': 33, 'KEEP': 10, 'PROGRESS': 20}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1409903 | sle_ctl | 5_2_route | 6.9 | drt_violations best 3324 last 3324 rows 8 | R5 iteration 5 report: 2649 of 4444 markers inside one 100 um box at x850 y3 | DRT-BOX-STALL: iteration 5 report: 2649 of 4444 markers inside one 100 um box at x850 y300 (> 1 | REPORT-ONLY: detail route with falling or in-box m |
| epyc14 | otc-2370445-8755 | 2370445 | s2close.queue | 12.9 | last meaningful line 12.8 h ago (10/10 lines) | NO-PROGRESS: no new non-iteration log line for 12.8 h | REPORT-ONLY: lane-own kit (PLACE-S81-LEAF decides; |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 35.6 | last meaningful line 21.1 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 21.1 h | WOULD-CANCEL (report mode) |
| epyc7 | otc-2471289-27039 | 2471289 | run | 28.6 | repair_TNS best 575530 last 575530 rows 7 | before-window best 583079, window best 575530 | NO-PROGRESS: repair_TNS best 575530 vs 583079 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 17.8 | last meaningful line 17.7 h ago (147/147 lines) | NO-PROGRESS: no new non-iteration log line for 17.7 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 17.2 | last meaningful line 17.0 h ago (175/175 lines) | NO-PROGRESS: no new non-iteration log line for 17.0 h | REPORT-ONLY: lane-own kit (S81-DISPATCH decides; n |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 96.7 | last meaningful line 20.9 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 20.9 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc9 | dpkit-kv3_hg_v1__r889141819-4142662 | kv3_hg_v1__r889141819 | 5_1_grt | 6.4 | grt rounds 1 overflow 5:24244 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | acl-167511 | acl | s2close.queue | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | acl-286766 | acl | s2close.queue | 0.0 | last meaningful line 0.0 h ago (84/84 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | acl-4062257 | acl | s2close.queue | 0.4 | last meaningful line 0.3 h ago (16/16 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3534502 | dsdv_slice_c1x_C__t5 | 4_1_cts | 3.2 | last meaningful line 0.1 h ago (7045/7045 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Eo-2430034 | kv3_hub_Eo | 3_5_place_dp | 3.6 | last meaningful line 0.0 h ago (143/143 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hub_Wi-4169429 | kv3_hub_Wi | 3_5_place_dp | 5.8 | last meaningful line 0.3 h ago (174/174 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl23f6a148-905219 | kv3_pc_v1 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2691971 | kv3_pc_v1 | 5_1_grt | 3.4 | last meaningful line 0.0 h ago (1482/1482 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-2874640 | kv3_pv_v4e | 5_2_route | 1.1 | last meaningful line 0.2 h ago (381/382 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-2096609 | kv3_pv_v7e | abstract_exact | 4.0 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | hei_dump_ff_4174486 | hei_dump_ff_4174486 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (17/17 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | hei_dump_tt_4174486 | hei_dump_tt_4174486 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (17/17 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | ot-rb-3679240-0-digest | ot-rb-3679240-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3936103-0-digest | ot-rb-3936103-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | ot-rb-3937362-0-digest | ot-rb-3937362-0-digest | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-194658-8455 | 194658 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-250159-20433 | 250159 | scan | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3438369 | s2eco-dp_kv3_pc_v1 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc10 | so_2006650_pg_86321 | so_2006650_pg_86321 | pg_check | 0.7 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pv_v4ne-1264496 | kv3_pv_v4ne | 3_5_place_dp | 1.5 | last meaningful line 0.1 h ago (78/78 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t2_att-1342747 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 1.4 | last meaningful line 0.7 h ago (294/1305 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t2-914702 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 1.9 | overflow best 0.3148 last 0.3148 rows 38 | YOUNG: stage 0.6 h < 1 h |  |
| epyc13 | otc-2396781-30656 | 2396781 | apply | 0.1 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-2440780-15908 | 2440780 | exact | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-1357523 | s2eco-dp_kv3_pc_v1 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_lepw_mu_C__t1-376130 | dsdv_slice_lepw_mu_C__t1 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (90/90 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | abstract_exact | 16.1 | last meaningful line 1.6 h ago (7/7 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | abstract_exact | 17.9 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1p4-1330640 | kv3_hg_v1p4 | 5_2_route | 7.0 | drt_violations best 120023 last 120023 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | kvpvtrim_sb_pv_v2 | kvpvtrim_sb_pv_v2 | stats_before | 2.2 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-1230307-22430 | 1230307 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (3/3 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | s81lane-bksel-fin | s81lane-bksel-fin | 6_report | 2.0 | last meaningful line 0.8 h ago (131/131 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg_v1p2-2107969 | kv3_hg_v1p2 | 5_1_grt | 3.3 | last meaningful line 0.8 h ago (423/1434 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-3768012 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 0.3 | last meaningful line 0.1 h ago (2358/2358 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t6-2408416 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 3.1 | last meaningful line 1.3 h ago (96/96 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | kvpvtrim_sb_pv_v2n | kvpvtrim_sb_pv_v2n | stats_before | 2.2 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-3168575-31624 | 3168575 | stats_before | 2.6 | last meaningful line 2.5 h ago (5/5 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc__cl5a95b461__r85c02c25c-3209266 | s2eco-dp_kv3_pc | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v12e-3164008 | s2eco-dp_kv3_pv_v12e | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pve-3319869 | s2eco-dp_kv3_pve | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | so_2926136_short_682ff120c3 | so_2926136_short_682ff120c3 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | so_2995176_short_694038cbb4 | so_2995176_short_694038cbb4 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | zen_mendel | zen_mendel | - | 2.2 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | abstract_exact | 16.8 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | abstract_exact | 22.3 | last meaningful line 1.7 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | s2close.queue | 23.1 | last meaningful line 1.3 h ago (3/3 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | abstract_exact | 23.0 | last meaningful line 0.7 h ago (9/9 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_2_yosys | 15.9 | last meaningful line 0.0 h ago (574/574 lines) | YOUNG: evidence 6.1 h < 7.5 h |  |
| epyc8 | ot-rb-1620331-0-digest | ot-rb-1620331-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1386022-22017 | 1386022 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | otc-1490354-23270 | 1490354 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | otc-1638852-30202 | 1638852 | winroute | 0.1 | last meaningful line 0.0 h ago (87/87 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv-100263 | s2eco-dp_kv3_pv | s2close.queue | 2.0 | last meaningful line 2.0 h ago (1/1 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v4-1609695 | s2eco-dp_kv3_pv_v4 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_kv3_pv_v6ne-1650924 | s2eco-dp_kv3_pv_v6ne | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t32-1187095 | s2eco-dp_ot_s81sl_leaf__t32 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | so_3069116_ff_73105 | so_3069116_ff_73105 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_3069116_tt_73105 | so_3069116_tt_73105 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | so_3707124_ff_99220 | so_3707124_ff_99220 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_3707124_tt_99220 | so_3707124_tt_99220 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3840345 | dsdv_slice_lepw_mu_C__t1 | 4_1_cts | 3.1 | last meaningful line 0.0 h ago (29/29 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mus_C__t1-2427970 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kit-3773722 | kit | abstract_exact | 20.3 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pc_v3-4058976 | kv3_pc_v3 | 5_1_grt | 2.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-599031 | kv3_pv_v1n | 5_1_grt | 6.0 | last meaningful line 3.0 h ago (409/1422 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3e-1164874 | kv3_pv_v3e | 5_1_grt | 2.2 | last meaningful line 1.0 h ago (406/1423 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2413729 | ot_s81sl_leaf__t56 | abstract_exact | 7.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 7.2 h < 7.5 h |  |
| epyc9 | kvpvtrim_sb_pv_v6n | kvpvtrim_sb_pv_v6n | stats_before | 2.1 | last meaningful line 2.0 h ago (5/5 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | ot-rb-27166-0-digest | ot-rb-27166-0-digest | abstract_exact | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ot-rb-3692678-0-digest | ot-rb-3692678-0-digest | s2close.queue | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1026762-9948 | 1026762 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-1026767-25145 | 1026767 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | otc-2578277-4619 | 2578277 | s2close.queue | 1.5 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-53151-32691 | 53151 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | otc-666898-4026 | 666898 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-3569067 | s2eco-dp_hd_lep0N | - | 3.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-2993675 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-3140611 | s2eco-dp_ot_s81sl_leaf__t3 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 13.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-659644 | s2eco-dp_ot_s81sl_leaf__t43 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-1086702 | s2eco-eng__t1 | route | 0.0 | last meaningful line 0.0 h ago (14/14 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_363190_short_7649176604 | so_363190_short_7649176604 | stage1_trim | 0.4 |  | NO-DATA: empty log |  |
| epyc9 | so_4030862_pg_67000 | so_4030862_pg_67000 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_744738_pg_66456 | so_744738_pg_66456 | pg_check | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-752532 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 5.7 | last meaningful line 5.0 h ago (1289/2304 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-102287 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 3.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-2582825 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 2.4 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-4142275 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 2.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p6-3540470 | s2eco-dp_kv3_hg_v1p6 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-3676454 | col_h9_r2__t1 | 5_2_route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-254351-28594 | 254351 | parent | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-3239971 | col_h10_r0_p1__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-375149 | s2eco-col_h9_r2__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc13 | dpkit-kv3_hub_C-1537751 | kv3_hub_C | 5_1_grt | 1.1 | grt_overflow best 0 last 135 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 17.9 | grt_hold_TNS best 1.13396e+06 last 1.13396e+06 rows 53 | before-window best 1.59276e+06, window best 1.13396e+06 | PROGRESS: grt_hold_TNS improved 28.8 % in window |  |
| epyc14 | otc-1704307-28198 | 1704307 | 5_2_route | 14.0 | drt_violations best 21 last 36 rows 52 | before-window best 115972, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc14 | otc-3405756-725 | 3405756 | run | 28.6 | repair_TNS best 190940 last 190940 rows 7 | before-window best 195040, window best 190940 | PROGRESS: repair_TNS improved 2.1 % in window |  |
| epyc14 | otc-3491616-29495 | 3491616 | s2close.queue | 10.8 | last meaningful line 10.8 h ago (14/14 lines) | PROGRESS: computing (1 cores), quiet 10.76 h < 12 h: silence is not a stall while the CPU  |  |
| epyc8 | acl-1493100 | acl | s2close.queue | 7.1 | last meaningful line 7.0 h ago (71/71 lines) | PROGRESS: computing (1 cores), quiet 7 h < 12 h: silence is not a stall while the CPU work |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2092360 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 11.6 | last meaningful line 9.2 h ago (303/1322 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc8 | otc-2467822-30324 | 2467822 | 5_1_grt | 26.2 | grt_hold_TNS best 750131 last 750131 rows 36 | before-window best 896622, window best 750131 | PROGRESS: grt_hold_TNS improved 16.3 % in window |  |
| epyc8 | otc-791289-14723 | 791289 | s2close.queue | 7.7 | last meaningful line 7.5 h ago (8/8 lines) | PROGRESS: computing (1 cores), quiet 7.53 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-330301 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_5_place_dp | 8.4 | last meaningful line 6.3 h ago (71/71 lines) | PROGRESS: computing (1 cores), quiet 6.28 h < 12 h: silence is not a stall while the CPU w |  |
| epyc9 | otc-2360337-2798 | 2360337 | s2close.queue | 7.3 | last meaningful line 7.2 h ago (203/203 lines) | PROGRESS: computing (0.95 cores), quiet 7.25 h < 12 h: silence is not a stall while the CP |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
