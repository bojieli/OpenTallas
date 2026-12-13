# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 11:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 1, 'YOUNG': 74, 'NO-DATA': 34, 'KEEP': 43, 'PROGRESS': 22, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-3567704-31607 | 3567704 | run | 6.3 | repair_TNS best 1.10716e+06 last 1.10716e+06 rows 7 | before-window best 1.11788e+06, window best 1.10716e+06 | NO-PROGRESS: repair_TNS best 1.10716e+06 vs 1.11788e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 22.1 | last meaningful line 14.0 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 14.0 h | CANCELLED |
| epyc14 | otc-3405756-725 | 3405756 | run | 15.1 | repair_TNS best 437919 last 437919 rows 6 | before-window best 445439, window best 437919 | NO-PROGRESS: repair_TNS best 437919 vs 445439 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 46.3 | overflow best 0.2268 last 0.5302 rows 4397 | before-window best 0.2268, window best 0.3783 | NO-PROGRESS: overflow best 0.3783 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2467822-30324 | 2467822 | run | 12.7 | repair_TNS best 1.02551e+06 last 1.02551e+06 rows 4 | before-window best 1.03079e+06, window best 1.02551e+06 | NO-PROGRESS: repair_TNS best 1.02551e+06 vs 1.03079e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 38.6 | overflow best 0.2186 last 0.3936 rows 2849 | before-window best 0.2186, window best 0.359 | NO-PROGRESS: overflow best 0.359 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 83.2 | last meaningful line 77.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 2.6 | grt rounds 2 overflow 5:56711 -> 10:1123 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 6.3 | last meaningful line 0.8 h ago (50/50 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 5_2_route | 6.3 | last meaningful line 0.5 h ago (377/378 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t13-2015430 | ot_s81sl_leaf__t13 | 5_1_grt | 1.5 | last meaningful line 0.8 h ago (283/1304 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3565399 | ot_s81sl_leaf__t26 | 5_2_route | 6.3 | drt_violations best 35239 last 35239 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-2823863 | ot_s81sl_leaf__t29 | 3_3_place_gp | 0.8 | overflow best 0.2973 last 0.5427 rows 113 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t72-2513957 | ot_s81sl_leaf__t72 | 5_1_grt | 1.1 | last meaningful line 0.1 h ago (293/295 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 3_3_place_gp | 6.3 | overflow best 0.1 last 0.1198 rows 922 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.3 | last meaningful line 2.0 h ago (99/99 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-3490757 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 6.3 | overflow best 0.2979 last 0.4496 rows 299 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc10 | otc-2962053-17548 | 2962053 | run | 3.9 | last meaningful line 2.5 h ago (1400/1400 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | otc-3271611-24473 | 3271611 | route | 0.5 | last meaningful line 0.1 h ago (184/184 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3277262-8916 | 3277262 | route | 0.5 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-3285703-21399 | 3285703 | route | 0.4 | last meaningful line 0.1 h ago (187/187 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3286182-16551 | 3286182 | route | 0.4 | last meaningful line 0.1 h ago (183/183 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3290336-320 | 3290336 | route | 0.4 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-3544785-24463 | 3544785 | signal | 6.3 | repair_TNS best 919624 last 919624 rows 1 | YOUNG: evidence 6.3 h < 7.5 h |  |
| epyc10 | otc-3803741-18572 | 3803741 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-3811841-2858 | 3811841 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3037228 | s2eco-dp_kv3_pc_v1 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 8.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-2250477 | s2eco-dp_ot_s81sl_leaf__t65 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc10 | so_1317113_short_81176de531 | so_1317113_short_81176de531 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 5_1_grt | 10.7 | last meaningful line 1.5 h ago (386/1393 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | kvlane_hubc_cts | kvlane_hubc_cts | 4_1_cts | 4.6 | repair_Violations best 16452 last 16695 rows 151 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | otc-2362814-6845 | 2362814 | grt_route | 4.4 | repair_Remaining best 272662 last 272662 rows 244 | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-1108624 | s2eco-dp_kv3_pc_v1 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-32657 | s2eco-dp_ot_s81sl_leaf__t25 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-4013080 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | so_789366_pg_39466 | so_789366_pg_39466 | abstract_exact | 0.9 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_2_route | 4.4 | last meaningful line 0.0 h ago (426/426 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | abstract_exact | 30.3 | last meaningful line 2.4 h ago (9/9 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-1157609 | kv3_sys_c | 5_2_route | 1.4 | last meaningful line 0.2 h ago (1268/1269 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1370187-30196 | 1370187 | 5_2_route | 1.0 | last meaningful line 0.3 h ago (301/302 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-1703864-7377 | 1703864 | 5_1_grt | 0.5 | last meaningful line 0.1 h ago (220/220 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1704307-28198 | 1704307 | 5_2_route | 0.5 | last meaningful line 0.0 h ago (425/425 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 62.8 |  | NO-DATA: no log found |  |
| epyc14 | otc-328504-27514 | 328504 | route | 2.7 | last meaningful line 0.4 h ago (316/316 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-330165-5749 | 330165 | route | 2.7 | last meaningful line 0.4 h ago (300/300 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-330752-19647 | 330752 | route | 2.7 | last meaningful line 0.4 h ago (316/316 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-1697164 | s2eco-dp_slw_hc2 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc14 | so_1867781_ff_48598 | so_1867781_ff_48598 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | so_1867781_tt_48598 | so_1867781_tt_48598 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | abstract_exact | 15.9 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | abstract_exact | 16.4 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | abstract_exact | 16.4 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | abstract_exact | 15.9 | last meaningful line 1.2 h ago (9/9 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | stage1 | 15.9 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-1456020-17465 | 1456020 | abstract_exact | 0.4 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-491628-25797 | 491628 | session | 4.3 | last meaningful line 0.0 h ago (1931/1931 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3767337 | s2eco-dp_kv3_pc_v1 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-3855320 | s2eco-dp_kv3_pc_v1 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc7 | so_2020384_ff_61777 | so_2020384_ff_61777 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | so_2020384_tt_61777 | so_2020384_tt_61777 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-3112242 | kv3_hg_v3 | 3_4_place_resized | 1.5 | repair_Remaining best 335211 last 335211 rows 168 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_2_route | 3.3 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-58875 | kv3_pv_v1e | 4_1_cts | 3.3 | last meaningful line 0.0 h ago (8845/8846 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 8.8 | drt_violations best 99868 last 99868 rows 1 | YOUNG: evidence 6.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 9.6 | last meaningful line 0.5 h ago (389/390 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 9.6 | last meaningful line 0.8 h ago (393/394 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 0.1 h ago (817/817 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | abstract_exact | 11.0 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-766797-16707 | 766797 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 7.4 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 6.8 | last meaningful line 0.5 h ago (350/351 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-1658951 | ot_s81sl_leaf__t6 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-2511466 | ot_s81sl_leaf__t69 | 5_2_route | 1.6 | drt_violations best 23030 last 23030 rows 1 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 4.8 | overflow best 0.302 last 0.3708 rows 200 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | ot-canary-2066566 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-1028646-4162 | 1028646 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1899944-27244 | 1899944 | route | 1.8 | last meaningful line 0.4 h ago (307/307 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 4.3 | last meaningful line 4.2 h ago (147/147 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 3.7 | last meaningful line 3.5 h ago (175/175 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | otc-4171489-4370 | 4171489 | run | 2.8 | last meaningful line 0.5 h ago (12479/12480 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-833622-19546 | 833622 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-902751-25997 | 902751 | route | 2.3 | last meaningful line 0.2 h ago (293/293 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-907127-16704 | 907127 | route | 2.3 | last meaningful line 0.2 h ago (423/423 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-917754-7522 | 917754 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-647723 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 5.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_ctl-1238754 | s2eco-dp_hd_ctl | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-1893586 | s2eco-dp_hd_lep0N | - | 1.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-937226 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635942 | s2eco-dp_ot_s81sl_leaf__t3 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-2148636 | s2eco-dp_ot_s81sl_leaf__t73 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3149016 | s2eco-dp_slw_su_c | - | 6.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-590242 | s2eco-eng__t1 | route | 0.7 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | so_991300_short_16a5c24dc7 | so_991300_short_16a5c24dc7 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 4_1_cts | 12.6 | last meaningful line 4.0 h ago (8259/8259 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | s2close.queue | 32.0 | last meaningful line 3.3 h ago (4/4 lines) | YOUNG: evidence 7.3 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | s2close.queue | 32.2 | last meaningful line 2.5 h ago (6/6 lines) | YOUNG: evidence 6.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | abstract_exact | 32.5 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | ot-rb-3758536-0-digest | ot-rb-3758536-0-digest | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-1181827-9209 | 1181827 | trial | 0.7 | last meaningful line 0.0 h ago (455/455 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-1264755-23826 | 1264755 | 5_1_grt | 3.2 | last meaningful line 0.2 h ago (243/243 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1311852-28798 | 1311852 | trial | 0.6 | last meaningful line 0.0 h ago (741/741 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-1762252-13810 | 1762252 | s2close.queue | 0.6 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | otc-2177544-17862 | 2177544 | 4_1_cts | 4.6 | repair_Violations best 6229 last 6229 rows 6 | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | otc-3798881-31630 | 3798881 | 4_1_cts | 5.8 | repair_Violations best 6560 last 6560 rows 101 | YOUNG: evidence 5.8 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-1820595 | s2eco-dp_kv3_hg | s2close.queue | 2.5 | last meaningful line 2.5 h ago (1/1 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-612103 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-413085 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 0.7 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-3750394 | s2eco-dp_ot_s81sl_leaf__t75 | - | 1.7 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3582298 | col_h10_r2__t1 | 5_2_route | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3587084 | col_h10_r2__t1 | 5_2_route | 6.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3717638 | s2eco-col_h9_r2__t1 | - | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3879579 | s2eco-col_h9_r2__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-4003640 | s2eco-col_h9_r2__t1 | - | 1.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 5_2_route | 10.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_2_route | 7.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3159454 | s2eco-col_h9_r1__t1 | - | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 12.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 5_2_route | 3.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | abstract_exact | 12.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2394417 | col_h9_r0_p5__t1 | 5_1_grt | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-4081387 | col_h9_r2__t1 | 5_2_route | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-4126195-10106 | 4126195 | abstract_exact | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 19.9 | last meaningful line 1.7 h ago (449/450 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 11.0 | drt_violations best 86833 last 86833 rows 1 | before-window best 86833, window best 86833 | PROGRESS: drt_violations: active iteration at 66408 < best completed total 86833 (in-itera |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | abstract_exact | 9.4 | last meaningful line 0.4 h ago (7/7 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-cbf_q00_s2-2452637 | cbf_q00_s2 | 5_2_route | 5.5 | drt_violations best 0 last 0 rows 15 | PROGRESS: drt_violations reached 0 |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 12.4 | drt_violations best 120327 last 120327 rows 1 | before-window best 120327, window best 120327 | PROGRESS: drt_violations: active iteration at 33411 < best completed total 120327 (in-iter |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 10.6 | drt_violations best 234712 last 234712 rows 1 | before-window best 234712, window best 234712 | PROGRESS: drt_violations: active iteration at 38676 < best completed total 234712 (in-iter |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 10.0 | drt_violations best 231303 last 231303 rows 1 | before-window best 231303, window best 231303 | PROGRESS: drt_violations: active iteration at 121676 < best completed total 231303 (in-ite |  |
| epyc14 | otc-571162-7843 | 571162 | route | 8.1 | last meaningful line 0.4 h ago (369/369 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_2_route | 9.0 | drt_violations best 6229 last 6229 rows 3 | before-window best 101859, window best 6229 | PROGRESS: drt_violations improved 93.9 % in window |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 17.0 | drt_violations best 57 last 57 rows 54 | before-window best 143829, window best 57 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 15.1 | grt_hold_TNS best 932002 last 932002 rows 26 | before-window best 1.10283e+06, window best 932002 | PROGRESS: grt_hold_TNS improved 15.5 % in window |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 8.8 | drt_violations best 77211 last 77211 rows 1 | before-window best 77211, window best 77211 | PROGRESS: drt_violations: active iteration at 46534 < best completed total 77211 (in-itera |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 9.5 | drt_violations best 97396 last 97396 rows 1 | before-window best 97396, window best 97396 | PROGRESS: drt_violations: active iteration at 86300 < best completed total 97396 (in-itera |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 11.0 | drt_violations best 91866 last 91866 rows 1 | before-window best 91866, window best 91866 | PROGRESS: drt_violations: active iteration at 36451 < best completed total 91866 (in-itera |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 12.4 | drt_violations best 15 last 15 rows 48 | before-window best 257165, window best 15 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 12.6 | last meaningful line 0.2 h ago (496/496 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 6.8 | last meaningful line 1.5 h ago (321/322 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | s2close.queue | 32.0 | last meaningful line 3.5 h ago (4/4 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 11.4 | last meaningful line 7.3 h ago (85/85 lines) | PROGRESS: computing (1 cores), quiet 7.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 11.4 | last meaningful line 7.5 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 7.52 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 11.4 | last meaningful line 9.3 h ago (72/72 lines) | PROGRESS: computing (1 cores), quiet 9.27 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | otc-577591-415 | 577591 | 3_5_place_dp | 7.3 | repair_Violations best 1.03505e+06 last 1.03505e+06 rows 41 | before-window best 2.65823e+06, window best 1.03505e+06 | PROGRESS: repair_Violations improved 61.1 % in window |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 39.4 |  | PAUSED: container cgroup is frozen |  |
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
