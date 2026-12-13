# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 12:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 1, 'YOUNG': 63, 'NO-DATA': 38, 'KEEP': 42, 'PROGRESS': 22, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-3544785-24463 | 3544785 | signal | 6.8 | repair_TNS best 908903 last 908903 rows 7 | before-window best 919624, window best 908903 | NO-PROGRESS: repair_TNS best 908903 vs 919624 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc10 | otc-3567704-31607 | 3567704 | run | 6.8 | repair_TNS best 1.09674e+06 last 1.09674e+06 rows 6 | before-window best 1.10569e+06, window best 1.09674e+06 | NO-PROGRESS: repair_TNS best 1.09674e+06 vs 1.10569e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 22.6 | last meaningful line 14.5 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 14.5 h | CANCELLED |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 46.5 | overflow best 0.2268 last 0.456 rows 4420 | before-window best 0.2268, window best 0.3783 | NO-PROGRESS: overflow best 0.3783 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2467822-30324 | 2467822 | run | 12.9 | repair_TNS best 1.02188e+06 last 1.02188e+06 rows 6 | before-window best 1.03079e+06, window best 1.02188e+06 | NO-PROGRESS: repair_TNS best 1.02188e+06 vs 1.03079e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 39.1 | overflow best 0.2186 last 0.4342 rows 2888 | before-window best 0.2186, window best 0.359 | NO-PROGRESS: overflow best 0.359 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 83.7 | last meaningful line 77.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc8 | dpkit-kv3_pv_v1e-58875 | kv3_pv_v1e | 5_1_grt | 3.6 | grt rounds 2 overflow 5:67143 -> 10:22265 | GRT-LABEL: DESIGN-FAIL: overflow 22265 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 6.8 | last meaningful line 1.3 h ago (50/50 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 5_2_route | 6.8 | last meaningful line 0.5 h ago (379/380 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3565399 | ot_s81sl_leaf__t26 | 5_2_route | 6.8 | drt_violations best 6738 last 6738 rows 2 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t72-2513957 | ot_s81sl_leaf__t72 | 5_1_grt | 1.6 | last meaningful line 0.5 h ago (293/1302 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 3_3_place_gp | 6.8 | overflow best 0.1 last 0.118 rows 981 | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 6.8 | last meaningful line 2.5 h ago (99/99 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-3490757 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 6.8 | overflow best 0.2979 last 0.4298 rows 335 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | otc-3271611-24473 | 3271611 | route | 1.0 | last meaningful line 0.5 h ago (185/185 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3277262-8916 | 3277262 | route | 1.0 | last meaningful line 0.2 h ago (164/164 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-3290336-320 | 3290336 | route | 0.9 | last meaningful line 0.5 h ago (187/187 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc10 | otc-3845090-26577 | 3845090 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | otc-3982745-9566 | 3982745 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-4039175-1368 | 4039175 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3037228 | s2eco-dp_kv3_pc_v1 | - | 3.8 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-3489256 | s2eco-dp_kv3_pc_v1 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3803668 | s2eco-dp_ot_s81sl_leaf__t28 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 9.4 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-3811815 | s2eco-dp_ot_s81sl_leaf__t62 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-2250477 | s2eco-dp_ot_s81sl_leaf__t65 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 5_1_grt | 11.2 | last meaningful line 2.0 h ago (386/1394 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | kvlane_hubc_cts | kvlane_hubc_cts | 4_1_cts | 5.1 | repair_Violations best 16188 last 16188 rows 70 | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 4.9 | grt_hold_TNS best 3.1559e+06 last 3.1559e+06 rows 3 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-1108624 | s2eco-dp_kv3_pc_v1 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-32657 | s2eco-dp_ot_s81sl_leaf__t25 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-4013080 | s2eco-dp_ot_s81sl_leaf__t65 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc13 | so_789366_pg_39466 | so_789366_pg_39466 | abstract_exact | 1.4 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-2452637 | cbf_q00_s2 | generate_abstract | 6.0 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_2_route | 3.1 | last meaningful line 0.0 h ago (188/188 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_2_route | 4.9 | last meaningful line 0.3 h ago (434/434 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-1157609 | kv3_sys_c | 5_2_route | 1.9 | last meaningful line 0.3 h ago (1274/1275 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | otc-1370187-30196 | 1370187 | 5_2_route | 1.5 | last meaningful line 0.3 h ago (305/306 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-1703864-7377 | 1703864 | 5_1_grt | 1.0 | last meaningful line 0.4 h ago (337/1360 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1704307-28198 | 1704307 | 5_2_route | 1.0 | last meaningful line 0.3 h ago (434/434 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 63.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-328504-27514 | 328504 | route | 3.2 | last meaningful line 0.1 h ago (320/320 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | otc-330165-5749 | 330165 | route | 3.2 | last meaningful line 0.4 h ago (302/302 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | otc-330752-19647 | 330752 | route | 3.2 | last meaningful line 0.1 h ago (320/320 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-1697164 | s2eco-dp_slw_hc2 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | so_1867781_short_9a49187b08 | so_1867781_short_9a49187b08 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_2065869_ff_2395 | so_2065869_ff_2395 | signoff_stage2_20261213_193736 | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | so_2065869_tt_2395 | so_2065869_tt_2395 | signoff_stage2_20261213_193736 | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | so_2232320_short_31a95c2b04 | so_2232320_short_31a95c2b04 | generate_abstract | 0.1 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 6_report | 17.5 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | abstract_exact | 16.4 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | abstract_exact | 16.9 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | abstract_exact | 16.9 | last meaningful line 0.9 h ago (9/9 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | abstract_exact | 16.4 | last meaningful line 1.7 h ago (9/9 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | otc-1456020-17465 | 1456020 | abstract_exact | 0.9 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-491628-25797 | 491628 | session | 4.8 | last meaningful line 0.0 h ago (2169/2169 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3767337 | s2eco-dp_kv3_pc_v1 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-3855320 | s2eco-dp_kv3_pc_v1 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc7 | so_2020384_short_0c1a5dd5ad | so_2020384_short_0c1a5dd5ad | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2819299_ff_75138 | so_2819299_ff_75138 | s2close.queue | 0.5 | last meaningful line 0.4 h ago (2/2 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_c1x_C__t9-1051053 | dsdv_slice_c1x_C__t9 | 2_1_floorplan | 0.1 | last meaningful line 0.0 h ago (109/109 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-772994 | kv3_pc_v1 | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (163/163 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_2_route | 3.6 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 9.9 | last meaningful line 0.7 h ago (389/390 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 9.9 | last meaningful line 1.0 h ago (393/394 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 2.6 | last meaningful line 0.0 h ago (832/832 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | abstract_exact | 11.3 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | otc-766797-16707 | 766797 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 7.6 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 7.3 | last meaningful line 1.0 h ago (350/351 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t6-1658951 | ot_s81sl_leaf__t6 | 3_3_place_gp | 0.7 | overflow best 0.2479 last 0.2479 rows 40 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-2511466 | ot_s81sl_leaf__t69 | 5_2_route | 2.1 | drt_violations best 23030 last 23030 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 5.3 | overflow best 0.2979 last 0.5021 rows 232 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc9 | otc-1028646-4162 | 1028646 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc9 | otc-1899944-27244 | 1899944 | route | 2.3 | last meaningful line 0.4 h ago (309/309 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 4.8 | last meaningful line 4.7 h ago (147/147 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 4.2 | last meaningful line 4.0 h ago (175/175 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | otc-4171489-4370 | 4171489 | 5_1_grt | 3.3 | last meaningful line 2.2 h ago (327/1346 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-833622-19546 | 833622 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-902751-25997 | 902751 | route | 2.8 | last meaningful line 0.2 h ago (295/295 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-907127-16704 | 907127 | route | 2.8 | last meaningful line 0.2 h ago (425/425 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | otc-917754-7522 | 917754 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-647723 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 6.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-1893586 | s2eco-dp_hd_lep0N | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-937226 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 5.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-2179852 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635942 | s2eco-dp_ot_s81sl_leaf__t3 | - | 4.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t41-4160850 | s2eco-dp_ot_s81sl_leaf__t41 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-2148636 | s2eco-dp_ot_s81sl_leaf__t73 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3149016 | s2eco-dp_slw_su_c | - | 7.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-590242 | s2eco-eng__t1 | route | 1.2 | last meaningful line 0.2 h ago (401/401 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | so_2489297_short_53739ba8ed | so_2489297_short_53739ba8ed | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 4_1_cts | 13.1 | last meaningful line 4.5 h ago (8259/8259 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | s2close.queue | 32.7 | last meaningful line 3.0 h ago (6/6 lines) | YOUNG: evidence 7.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | s2close.queue | 33.0 | last meaningful line 2.3 h ago (4/4 lines) | YOUNG: evidence 6.3 h < 7.5 h |  |
| intel2 | otc-1264755-23826 | 1264755 | 5_1_grt | 3.7 | last meaningful line 0.2 h ago (246/246 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | otc-2177544-17862 | 2177544 | ctsgrt | 5.1 | repair_Violations best 6553 last 6553 rows 55 | YOUNG: evidence 5.1 h < 7.5 h |  |
| intel2 | otc-4042006-6598 | 4042006 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-1820595 | s2eco-dp_kv3_hg | s2close.queue | 3.0 | last meaningful line 3.0 h ago (1/1 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r81da466fe-612103 | s2eco-dp_kv3_hg_v1p3__r81da466fe | - | 1.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r838481cd7-1751066 | s2eco-dp_kv3_hg_v1p3__r838481cd7 | - | 0.1 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_kv3_hg_v1p3__r8c662a835-413085 | s2eco-dp_kv3_hg_v1p3__r8c662a835 | - | 1.2 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-3750394 | s2eco-dp_ot_s81sl_leaf__t75 | - | 2.2 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3582298 | col_h10_r2__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3587084 | col_h10_r2__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3717638 | s2eco-col_h9_r2__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3879579 | s2eco-col_h9_r2__t1 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-4003640 | s2eco-col_h9_r2__t1 | - | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_2_route | 8.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3159454 | s2eco-col_h9_r1__t1 | - | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 12.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 5_2_route | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | abstract_exact | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2394417 | col_h9_r0_p5__t1 | 5_1_grt | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-4081387 | col_h9_r2__t1 | 5_2_route | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-4126195-10106 | 4126195 | abstract_exact | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 6.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 20.4 | last meaningful line 1.5 h ago (451/452 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 11.5 | drt_violations best 86833 last 86833 rows 1 | before-window best 86833, window best 86833 | PROGRESS: drt_violations: active iteration at 59255 < best completed total 86833 (in-itera |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | abstract_exact | 9.9 | last meaningful line 0.4 h ago (9/9 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 12.9 | drt_violations best 120327 last 120327 rows 1 | before-window best 120327, window best 120327 | PROGRESS: drt_violations: active iteration at 24369 < best completed total 120327 (in-iter |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 11.1 | drt_violations best 22750 last 22750 rows 2 | before-window best 234712, window best 22750 | PROGRESS: drt_violations improved 90.3 % in window |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 10.5 | drt_violations best 231303 last 231303 rows 1 | before-window best 231303, window best 231303 | PROGRESS: drt_violations: active iteration at 92125 < best completed total 231303 (in-iter |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 15.6 | grt_hold_TNS best 427960 last 427960 rows 45 | before-window best 623218, window best 427960 | PROGRESS: grt_hold_TNS improved 31.3 % in window |  |
| epyc14 | otc-571162-7843 | 571162 | route | 8.6 | last meaningful line 0.4 h ago (371/371 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_2_route | 9.5 | drt_violations best 54 last 54 rows 28 | before-window best 101859, window best 54 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 15.6 | grt_hold_TNS best 916237 last 916237 rows 27 | before-window best 1.09061e+06, window best 916237 | PROGRESS: grt_hold_TNS improved 16.0 % in window |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 9.1 | drt_violations best 77211 last 77211 rows 1 | before-window best 77211, window best 77211 | PROGRESS: drt_violations: active iteration at 42526 < best completed total 77211 (in-itera |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 9.1 | drt_violations best 99868 last 99868 rows 1 | before-window best 99868, window best 99868 | PROGRESS: drt_violations: active iteration at 91932 < best completed total 99868 (in-itera |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 9.7 | drt_violations best 97396 last 97396 rows 1 | before-window best 97396, window best 97396 | PROGRESS: drt_violations: active iteration at 73952 < best completed total 97396 (in-itera |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 11.3 | drt_violations best 91866 last 91866 rows 1 | before-window best 91866, window best 91866 | PROGRESS: drt_violations: active iteration at 27216 < best completed total 91866 (in-itera |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 12.7 | drt_violations best 15 last 15 rows 50 | before-window best 257165, window best 15 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 12.9 | last meaningful line 0.4 h ago (496/496 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 7.3 | last meaningful line 1.0 h ago (323/324 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | s2close.queue | 32.5 | last meaningful line 3.8 h ago (4/4 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | s2close.queue | 32.5 | last meaningful line 4.0 h ago (4/4 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 11.9 | last meaningful line 0.0 h ago (175/175 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 11.9 | last meaningful line 8.0 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 8.02 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | otc-3798881-31630 | 3798881 | 4_1_cts | 6.3 | repair_Violations best 6404 last 6404 rows 42 | before-window best 6786, window best 6404 | PROGRESS: repair_Violations improved 5.6 % in window |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 39.9 |  | PAUSED: container cgroup is frozen |  |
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
