# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 03:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'UNSIGNABLE': 2, 'GRT-LABEL': 3, 'YOUNG': 108, 'NO-DATA': 51, 'KEEP': 42, 'PROGRESS': 22, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 23.8 | last meaningful line 20.3 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 20.3 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc14 | otc-2170129-12493 | 2170129 | 5_1_grt | 3.3 | grt_hold_TNS best 918532 last 918532 rows 6 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -334.43 ps (< -300, gate TT >= -42); job age 3. | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc14 | otc-2171488-25550 | 2171488 | signal | 3.3 | repair_TNS best 790208 last 790208 rows 3 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -320.54 ps (< -300, gate TT >= -42); job age 3. | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc14 | otc-3405756-725 | 3405756 | run | 6.9 | repair_TNS best 702166 last 702166 rows 7 | before-window best 713272, window best 702166 | NO-PROGRESS: repair_TNS best 702166 vs 713272 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 38.0 | overflow best 0.2268 last 0.4552 rows 3650 | before-window best 0.2268, window best 0.3842 | NO-PROGRESS: overflow best 0.3842 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 30.3 | overflow best 0.2186 last 0.4622 rows 2168 | before-window best 0.2186, window best 0.3646 | NO-PROGRESS: overflow best 0.3646 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 74.9 | last meaningful line 74.8 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 74.8 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-529114 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 6.9 | grt rounds 2 overflow 5:50633 -> 10:43041 | GRT-LABEL: DESIGN-FAIL: overflow 43041 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_1_grt | 0.6 | grt rounds 2 overflow 5:10597 -> 10:5430 | GRT-LABEL: DESIGN-FAIL: overflow 5430 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_1_grt | 0.6 | grt rounds 2 overflow 5:61557 -> 10:9282 | GRT-LABEL: DESIGN-FAIL: overflow 9282 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 11.7 | last meaningful line 1.8 h ago (437/438 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_1_grt | 2.8 | last meaningful line 0.1 h ago (232/232 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2704177-685 | 2704177 | 3_3_place_gp | 1.6 | overflow best 0.1991 last 0.1991 rows 43 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | otc-3635150-30641 | 3635150 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc10 | otc-3751965-12477 | 3751965 | place | 0.8 | last meaningful line 0.0 h ago (268/268 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-4063408-17649 | 4063408 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-4068772-10111 | 4068772 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | otc-631856-13730 | 631856 | ctsgrt | 3.0 | last meaningful line 0.1 h ago (81/81 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-633283 | s2eco-dp_hd_lep0N | - | 8.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4094844 | s2eco-dp_kv3_pc_v1 | s2close.queue | 3.5 | last meaningful line 3.3 h ago (7/7 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3992344 | s2eco-dp_kv3_pc_v1 | - | 8.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-1817721 | s2eco-dp_kv3_pc_v1 | - | 7.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3961179 | s2eco-dp_ot_s81sl_leaf__t28 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-976741 | s2eco-dp_ot_s81sl_leaf__t54 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-4070889 | s2eco-dp_ot_s81sl_leaf__t62 | s2close.queue | 3.5 | last meaningful line 3.5 h ago (17/17 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t10_14 | tiles_chainSb_tiles_t10_14 | drt | 0.8 | last meaningful line 0.0 h ago (657/657 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t16_20 | tiles_chainSb_tiles_t16_20 | drt | 0.5 | last meaningful line 0.1 h ago (412/412 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t7_24 | tiles_chainSb_tiles_t7_24 | drt | 0.2 | last meaningful line 0.0 h ago (691/691 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t8_1 | tiles_chainSb_tiles_t8_1 | drt | 0.0 | last meaningful line 0.0 h ago (812/812 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 1.2 h ago (132/132 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3688798 | dsdv_slice_c1x_C__t9 | 3_4_place_resized | 3.9 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-1164349 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3705132 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 8.1 | last meaningful line 2.3 h ago (340/1348 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-1568103 | hd_lep0N | abstract_exact | 10.9 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3290574 | kv3_pc_v1 | 6_report | 8.6 | last meaningful line 0.2 h ago (146/146 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (296/1311 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 8.0 | last meaningful line 0.0 h ago (330/331 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-1387131 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 6.0 | overflow best 0.2979 last 0.4944 rows 321 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc13 | kvlane_hubc_dp | kvlane_hubc_dp | 3_5_place_dp | 3.1 | last meaningful line 2.6 h ago (167/167 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc13 | otc-2958775-2069 | 2958775 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | otc-3082835-4883 | 3082835 | apply | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3131602-9814 | 3131602 | winroute | 0.1 | last meaningful line 0.0 h ago (286/286 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3183423-1918 | 3183423 | reduce | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3193017-14326 | 3193017 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-3513221-13207 | 3513221 | - | 4.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_kv3_hub_Ei-1752354 | s2eco-dp_kv3_hub_Ei | route | 0.7 | last meaningful line 0.0 h ago (482/482 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_io_cor_v1-4044996 | s2eco-dp_kv3_io_cor_v1 | route | 3.0 | last meaningful line 0.1 h ago (463/463 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2286121 | s2eco-dp_ot_s81sl_leaf__t25 | - | 8.8 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2447463 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_1831397_ff_78121 | so_1831397_ff_78121 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | so_1831397_tt_78121 | so_1831397_tt_78121 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | so_2904731_ff_75477 | so_2904731_ff_75477 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | so_2904731_tt_75477 | so_2904731_tt_75477 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc13 | tiles_chainSb_tiles_t12_13 | tiles_chainSb_tiles_t12_13 | drt | 0.5 | last meaningful line 0.0 h ago (386/386 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t22_17 | tiles_chainSb_tiles_t22_17 | drt | 0.0 | last meaningful line 0.0 h ago (564/564 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t27_5 | tiles_chainSb_tiles_t27_5 | drt | 0.2 | last meaningful line 0.0 h ago (708/708 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t5_17 | tiles_chainSb_tiles_t5_17 | drt | 0.3 | last meaningful line 0.0 h ago (626/626 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t8_24 | tiles_chainSb_tiles_t8_24 | drt | 1.0 | last meaningful line 0.0 h ago (903/903 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-350786 | cbf_q00_s2 | 5_2_route | 5.3 | drt_violations best 129586 last 129586 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 5_2_route | 35.2 | last meaningful line 0.2 h ago (291/292 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 5_2_route | 22.0 | drt_violations best 346 last 346 rows 6 | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_1_grt | 4.1 | last meaningful line 0.3 h ago (1473/1494 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2967873 | sle_ctl | 5_1_grt | 2.2 | last meaningful line 0.5 h ago (302/1310 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_1_grt | 1.7 | last meaningful line 0.2 h ago (302/1308 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | 5_2_route | 39.8 | drt_violations best 75465 last 75465 rows 1 | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1886602 | slw_fe_v2 | 5_2_route | 9.7 | drt_violations best 187526 last 187526 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3378078 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 6.9 | last meaningful line 2.3 h ago (2398/3405 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | otc-114859-26937 | 114859 | replay | 0.4 | last meaningful line 0.0 h ago (491/491 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-124411-8688 | 124411 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-1322067-25365 | 1322067 | route | 4.4 | last meaningful line 0.0 h ago (1575/1575 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc14 | otc-165909-7642 | 165909 | route | 0.4 | last meaningful line 0.1 h ago (163/163 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-180113-13310 | 180113 | route | 0.4 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-259195-11839 | 259195 | run | 0.3 | last meaningful line 0.0 h ago (137/137 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-274210-22208 | 274210 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-288398-21618 | 288398 | - | 54.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-2988183-10915 | 2988183 | run | 2.2 | last meaningful line 0.1 h ago (10395/10395 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-2989129-11467 | 2989129 | runG | 2.2 | last meaningful line 0.1 h ago (1707/1707 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-2990869-28425 | 2990869 | 3_3_place_gp | 2.2 | overflow best 0.0995 last 0.0995 rows 44 | YOUNG: stage 0.7 h < 1 h |  |
| epyc14 | otc-2996714-25686 | 2996714 | runG | 2.2 | last meaningful line 0.0 h ago (1777/1777 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-324892-16512 | 324892 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-3364742-10133 | 3364742 | 4_1_cts | 1.7 | last meaningful line 0.0 h ago (5502/5503 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-400693-21423 | 400693 | TT | 0.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-409476-19136 | 409476 | winroute | 0.1 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-436058-13026 | 436058 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-457418-17063 | 457418 | place | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-2816173 | s2eco-dp_slw_hc2 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | so_178210_short_30a8e5de53 | so_178210_short_30a8e5de53 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_260595_ff_87014 | so_260595_ff_87014 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_260595_tt_87014 | so_260595_tt_87014 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_1_grt | 0.8 | last meaningful line 0.3 h ago (234/234 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 7.6 | last meaningful line 0.8 h ago (404/405 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_2_route | 8.2 | drt_violations best 84083 last 84083 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_2_route | 8.2 | drt_violations best 75118 last 75118 rows 1 | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | 5_2_route | 7.6 | last meaningful line 0.3 h ago (387/388 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_2_route | 7.6 | last meaningful line 0.5 h ago (377/378 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | otc-1823469-4169 | 1823469 | session | 4.6 | last meaningful line 0.0 h ago (1043/1043 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 6.9 | grt_hold_TNS best 1.15343e+06 last 1.15343e+06 rows 7 | YOUNG: evidence 6.7 h < 7.5 h |  |
| epyc7 | otc-29093-8996 | 29093 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-4121955-30853 | 4121955 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-538185-20211 | 538185 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-1040171 | s2eco-dp_kv3_pc_v1 | - | 4.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-1465584 | s2eco-dp_kv3_pc_v1 | - | 4.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | 5_2_route | 4.2 | drt_violations best 134073 last 134073 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-3240743 | kv3_hg_v3 | 3_5_place_dp | 3.9 | last meaningful line 0.1 h ago (226/226 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4ne-2381583 | kv3_pv_v4ne | 4_1_cts | 1.4 | last meaningful line 0.2 h ago (7276/7276 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 4_1_cts | 1.4 | last meaningful line 0.2 h ago (7987/7987 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 4_1_cts | 1.4 | last meaningful line 0.2 h ago (81/81 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (362/1373 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | 5_2_route | 2.8 | last meaningful line 0.2 h ago (305/306 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 2.8 | last meaningful line 0.2 h ago (178/178 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 4.2 | drt_violations best 257165 last 257165 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | otc-2467822-30324 | 2467822 | run | 4.4 | repair_TNS best 1.16929e+06 last 1.16929e+06 rows 6 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 4.4 | last meaningful line 0.2 h ago (431/431 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | otc-2846957-16253 | 2846957 | s2close.queue | 4.2 | last meaningful line 4.0 h ago (70/70 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-2299527 | s2eco-dp_kv3_pc_v1 | s2close.queue | 4.5 | last meaningful line 4.3 h ago (5/5 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3817413 | s2eco-dp_ot_s81sl_leaf__t51 | - | 3.5 |  | NO-DATA: no log found |  |
| epyc8 | so_3428624_ff_7649 | so_3428624_ff_7649 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (146/146 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | so_3428624_tt_7649 | so_3428624_tt_7649 | s2close.queue | 1.2 | last meaningful line 1.0 h ago (146/146 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t11_28 | tiles_chainSb_tiles_t11_28 | drt | 0.2 | last meaningful line 0.0 h ago (488/488 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t16_25 | tiles_chainSb_tiles_t16_25 | drt | 0.2 | last meaningful line 0.0 h ago (450/450 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t19_19 | tiles_chainSb_tiles_t19_19 | drt | 0.0 | last meaningful line 0.0 h ago (575/575 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t23_13 | tiles_chainSb_tiles_t23_13 | drt | 0.3 | last meaningful line 0.1 h ago (392/392 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t7_19 | tiles_chainSb_tiles_t7_19 | drt | 0.1 | last meaningful line 0.0 h ago (650/650 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t9_18 | tiles_chainSb_tiles_t9_18 | drt | 0.0 | last meaningful line 0.0 h ago (395/395 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kit-2851217 | kit | abstract_exact | 18.7 | last meaningful line 1.6 h ago (9/9 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | otc-132161-62 | 132161 | s2close.queue | 5.1 | last meaningful line 4.5 h ago (13/13 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | otc-2150749-20432 | 2150749 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3161035-17057 | 3161035 | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-4041446-23864 | 4041446 | center.truth | 0.9 |  | NO-DATA: empty log |  |
| epyc9 | otc-559464-8797 | 559464 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-560978-16800 | 560978 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-3907869 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 7.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 7.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-4133757 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-3843571 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-237709 | s2eco-dp_ot_s81sl_leaf__t12 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3612500 | s2eco-dp_ot_s81sl_leaf__t12 | - | 8.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635440 | s2eco-dp_ot_s81sl_leaf__t3 | - | 14.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-206825 | s2eco-dp_ot_s81sl_leaf__t41 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2438870 | s2eco-dp_slw_su_c | - | 9.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-273917 | s2eco-eng__t1 | route | 4.8 | last meaningful line 0.2 h ago (465/465 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | so_2896454_ff_33227 | so_2896454_ff_33227 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | so_2896454_tt_33227 | so_2896454_tt_33227 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chainSb_tiles_t13_7 | tiles_chainSb_tiles_t13_7 | drt | 0.4 | last meaningful line 0.0 h ago (822/822 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t17_19 | tiles_chainSb_tiles_t17_19 | drt | 0.5 | last meaningful line 0.0 h ago (643/643 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t18_24 | tiles_chainSb_tiles_t18_24 | drt | 0.9 | last meaningful line 0.0 h ago (741/741 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t22_24 | tiles_chainSb_tiles_t22_24 | drt | 0.1 | last meaningful line 0.0 h ago (586/586 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t28_10 | tiles_chainSb_tiles_t28_10 | drt | 0.2 | last meaningful line 0.0 h ago (600/600 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t6_6 | tiles_chainSb_tiles_t6_6 | drt | 0.3 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 4.4 | overflow best 0.9259 last 0.9259 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-897855 | dsdv_slice_c3x_C__t1 | 3_4_place_resized | 4.4 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2817333 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 4.9 | last meaningful line 2.8 h ago (50/50 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2870779 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 4.9 | last meaningful line 0.3 h ago (342/344 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | abstract_exact | 25.0 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2570529 | ot_s81sl_leaf__t75 | 5_2_route | 4.9 | drt_violations best 61124 last 61124 rows 1 | YOUNG: evidence 4.9 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_3_place_gp | 3.1 | overflow best 0.2935 last 0.2935 rows 39 | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_4_place_resized | 3.1 | repair_Remaining best 162781 last 162781 rows 217 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 3.1 | last meaningful line 1.0 h ago (72/72 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-1611094-29668 | 1611094 | ctsgrt | 2.6 | last meaningful line 0.2 h ago (63/63 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | otc-2161826-24185 | 2161826 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | otc-3509015-31785 | 3509015 | abstract_exact | 1.5 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | otc-459615-16413 | 459615 | 4_1_cts | 3.2 | last meaningful line 0.2 h ago (56/56 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel2 | so_3219742_pg_90341 | so_3219742_pg_90341 | - | 0.4 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 26.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3268345 | s2eco-col_h9_r2__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3598977 | s2eco-col_h9_r2__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3638573 | s2eco-col_h9_r2__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3646958 | s2eco-col_h9_r2__t1 | - | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2903620_short_156f113ff0 | so_2903620_short_156f113ff0 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 4_2_tapbal_grt | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-631612 | s2eco-col_h9_r1__t1 | - | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_2_route | 4.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-211259-16435 | 211259 | - | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3799484 | s2eco-dp_col_h9_r0_p2__t1 | - | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2273367_ff_76117 | so_2273367_ff_76117 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_2273367_tt_76117 | so_2273367_tt_76117 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 53.5 | drt_violations best 90 last 90 rows 14 | before-window best 83429, window best 90 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 5_2_route | 11.7 | drt_violations best 46624 last 46624 rows 1 | before-window best 46624, window best 46624 | PROGRESS: drt_violations: active iteration at 13110 < best completed total 46624 (in-itera |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 25.0 | last meaningful line 8.8 h ago (5/5 lines) | PROGRESS: computing (6.23 cores), quiet 8.81 h < 12 h: silence is not a stall while the CP |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 25.0 | last meaningful line 9.8 h ago (4/4 lines) | PROGRESS: computing (6.07 cores), quiet 9.82 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_1_grt | 2.4 | grt_overflow best 0 last 73 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 13.9 | last meaningful line 5.7 h ago (12/12 lines) | PROGRESS: log still growing |  |
| epyc14 | otc-3499164-12349 | 3499164 | validate | 6.8 | last meaningful line 0.4 h ago (1850/1850 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 8.7 | drt_violations best 116185 last 116185 rows 1 | before-window best 116185, window best 116185 | PROGRESS: drt_violations: active iteration at 71191 < best completed total 116185 (in-iter |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 4_1_cts | 21.4 | last meaningful line 0.3 h ago (125/125 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 8.7 | drt_violations best 143829 last 143829 rows 1 | before-window best 143829, window best 143829 | PROGRESS: drt_violations: active iteration at 131351 < best completed total 143829 (in-ite |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-614223 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 8.0 | last meaningful line 7.5 h ago (1486/2495 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 7.9 | last meaningful line 1.3 h ago (2495/2496 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-615383 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 8.0 | last meaningful line 6.3 h ago (1451/2460 lines) | PROGRESS: computing (0.99 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 76.0 | last meaningful line 4.1 h ago (70/70 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 52.9 | overflow best 0.302 last 0.3154 rows 115 | before-window best 0.8745, window best 0.302 | PROGRESS: overflow improved 65.5 % in window |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 25.0 | last meaningful line 9.8 h ago (4/4 lines) | PROGRESS: computing (3.82 cores), quiet 9.82 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 25.0 | last meaningful line 9.8 h ago (4/4 lines) | PROGRESS: computing (4.27 cores), quiet 9.82 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 25.0 | last meaningful line 9.8 h ago (4/4 lines) | PROGRESS: computing (1.31 cores), quiet 9.82 h < 12 h: silence is not a stall while the CP |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 23.7 | drt_violations best 21 last 23 rows 58 | before-window best 115778, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 24.0 | drt_violations best 23 last 24 rows 53 | before-window best 115365, window best 23 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 23.7 | drt_violations best 21 last 22 rows 58 | before-window best 112371, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 24.2 | drt_violations best 21 last 23 rows 30 | before-window best 120741, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 31.1 |  | PAUSED: container cgroup is frozen |  |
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
