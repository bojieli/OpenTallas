# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 10:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 7, 'GRT-LABEL': 4, 'YOUNG': 74, 'NO-DATA': 38, 'KEEP': 44, 'PROGRESS': 19, 'PAUSED': 16}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 21.4 | last meaningful line 13.2 h ago (12/12 lines) | NO-PROGRESS: no new non-iteration log line for 13.2 h | CANCELLED |
| epyc14 | otc-3405756-725 | 3405756 | run | 14.4 | repair_TNS best 457239 last 457239 rows 2 | before-window best 458517, window best 457239 | NO-PROGRESS: repair_TNS best 457239 vs 458517 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 45.5 | overflow best 0.2268 last 0.416 rows 4328 | before-window best 0.2268, window best 0.3878 | NO-PROGRESS: overflow best 0.3878 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc8 | otc-2467822-30324 | 2467822 | run | 11.9 | repair_TNS best 1.03775e+06 last 1.03775e+06 rows 4 | before-window best 1.04303e+06, window best 1.03775e+06 | NO-PROGRESS: repair_TNS best 1.03775e+06 vs 1.04303e+06 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (CODEX-VISUAL-1212 decid |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 37.8 | overflow best 0.2186 last 0.5154 rows 2786 | before-window best 0.2186, window best 0.359 | NO-PROGRESS: overflow best 0.359 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 60.4 | overflow best 0.2979 last 0.3511 rows 496 | before-window best 0.2979, window best 0.3098 | NO-PROGRESS: overflow best 0.3098 vs 0.2979 before window: < 2 % in 6 h | CANCELLED |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 82.4 | last meaningful line 77.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 77.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc10 | otc-631856-13730 | 631856 | 5_1_grt | 10.5 | grt rounds 2 overflow 5:54618 -> 10:20698 | GRT-LABEL: DESIGN-FAIL: overflow 20698 at round 10 > 1000 |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 15.5 | grt rounds 2 overflow 5:61519 -> 10:40969 | GRT-LABEL: DESIGN-FAIL: overflow 40969 at round 10 > 1000 |  |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-405336 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 1.8 | grt rounds 1 overflow 5:56711 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | dpkit-kv3_hg_v1__r8dffc461a-3274923 | kv3_hg_v1__r8dffc461a | 5_1_grt | 3.7 | grt rounds 2 overflow 5:55981 -> 10:1207 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t5-3495031 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 5.6 | last meaningful line 0.1 h ago (50/50 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v4e-3497363 | kv3_pv_v4e | 5_2_route | 5.6 | last meaningful line 0.1 h ago (374/374 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 5_2_route | 10.3 | drt_violations best 86833 last 86833 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t13-2015430 | ot_s81sl_leaf__t13 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (283/287 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3565399 | ot_s81sl_leaf__t26 | 5_2_route | 5.5 | drt_violations best 35239 last 35239 rows 1 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t29-2823863 | ot_s81sl_leaf__t29 | 3_1_place_gp_skip_io | 0.1 | overflow best 0.8493 last 0.8725 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t6-288216 | ot_s81sl_leaf__t6 | 5_1_grt | 2.1 | last meaningful line 1.0 h ago (281/1300 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t7-1936184 | ot_s81sl_leaf__t7 | 3_3_place_gp | 0.8 | last meaningful line 0.5 h ago (292/292 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t72-2513957 | ot_s81sl_leaf__t72 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (9106/9106 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-sle_ctl__cla4f6f12f-3537627 | sle_ctl | 3_3_place_gp | 5.6 | overflow best 0.1468 last 0.5598 rows 825 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-3584119 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 5.5 | last meaningful line 1.3 h ago (99/99 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t7-3490757 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 5.6 | overflow best 0.2979 last 0.5853 rows 249 | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | otc-1974844-12588 | 1974844 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-1979997-23777 | 1979997 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc10 | otc-2962053-17548 | 2962053 | run | 3.1 | last meaningful line 1.8 h ago (1400/1400 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | otc-3544785-24463 | 3544785 | signal | 5.6 | repair_TNS best 935064 last 935064 rows 6 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | otc-3567704-31607 | 3567704 | run | 5.6 | repair_TNS best 1.12482e+06 last 1.12482e+06 rows 4 | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3037228 | s2eco-dp_kv3_pc_v1 | - | 2.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t47-4094793 | s2eco-dp_ot_s81sl_leaf__t47 | - | 8.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t65-2250477 | s2eco-dp_ot_s81sl_leaf__t65 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc10 | so_1317113_ff_37828 | so_1317113_ff_37828 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | so_1317113_tt_37828 | so_1317113_tt_37828 | - | 1.3 |  | NO-DATA: no log found |  |
| epyc10 | so_2113065_ff_14749 | so_2113065_ff_14749 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_2113065_tt_14749 | so_2113065_tt_14749 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc10 | so_2136372_short_1d2bb2c3d9 | so_2136372_short_1d2bb2c3d9 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_2167742_ff_93633 | so_2167742_ff_93633 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc10 | so_2167742_tt_93633 | so_2167742_tt_93633 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | 5_1_grt | 9.9 | last meaningful line 0.8 h ago (386/1391 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | kvlane_hubc_cts | kvlane_hubc_cts | 4_1_cts | 3.8 | repair_Violations best 16452 last 16695 rows 151 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc13 | otc-2362814-6845 | 2362814 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (2370/2370 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-4013929-12944 | 4013929 | s2close.queue | 1.7 | last meaningful line 1.5 h ago (10/10 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-32657 | s2eco-dp_ot_s81sl_leaf__t25 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | so_789366_pg_39466 | so_789366_pg_39466 | abstract_exact | 0.1 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_901998_ff_72777 | so_901998_ff_72777 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | so_901998_tt_72777 | so_901998_tt_72777 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbf_q00_s2-2452637 | cbf_q00_s2 | 5_2_route | 4.7 | drt_violations best 10999 last 10999 rows 2 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | abstract_exact | 29.5 | last meaningful line 1.6 h ago (9/9 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_sys_c-1157609 | kv3_sys_c | 5_1_grt | 0.7 | last meaningful line 0.2 h ago (1266/2271 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-1228625 | sle_ctl | 3_4_place_resized | 6.5 | last meaningful line 0.0 h ago (448/448 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1370187-30196 | 1370187 | 5_2_route | 0.3 | last meaningful line 0.0 h ago (288/288 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 62.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-328504-27514 | 328504 | route | 2.0 | last meaningful line 0.1 h ago (314/314 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-330165-5749 | 330165 | route | 2.0 | last meaningful line 0.4 h ago (296/296 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | otc-330752-19647 | 330752 | route | 2.0 | last meaningful line 0.1 h ago (314/314 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t44__clf4ea6d4b-320536 | s2eco-dp_ot_s81sl_leaf__t44 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc14 | so_1170106_tt_938 | so_1170106_tt_938 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_pv_v1n-1649478 | kv3_pv_v1n | 5_1_grt | 2.7 | last meaningful line 1.3 h ago (409/1418 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 6_report | 15.1 | last meaningful line 0.1 h ago (160/160 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | abstract_exact | 15.7 | last meaningful line 0.8 h ago (5/5 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | abstract_exact | 15.7 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | abstract_exact | 15.1 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | abstract_exact | 15.1 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | generate_abstract | 15.4 | last meaningful line 0.1 h ago (62/62 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-3941220-13560 | 3941220 | abstract_exact | 1.0 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-3945114-20149 | 3945114 | abstract_exact | 1.0 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-491628-25797 | 491628 | session | 3.6 | last meaningful line 0.0 h ago (1469/1469 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc7 | otc-503341-6357 | 503341 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-3767337 | s2eco-dp_kv3_pc_v1 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-3855320 | s2eco-dp_kv3_pc_v1 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | acl-1642526 | acl | s2close.queue | 2.3 | last meaningful line 2.3 h ago (6/6 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-3112242 | kv3_hg_v3 | 3_3_place_gp | 0.8 | overflow best 0.4266 last 0.4266 rows 3 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v12-43159 | kv3_pv_v12 | 5_1_grt | 2.6 | last meaningful line 0.5 h ago (362/1377 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-58875 | kv3_pv_v1e | 4_1_cts | 2.6 | last meaningful line 0.1 h ago (79/79 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v4-2191579 | kv3_pv_v4 | 5_2_route | 8.1 | last meaningful line 1.0 h ago (388/389 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5e-2382011 | kv3_pv_v5e | 5_2_route | 8.9 | last meaningful line 0.7 h ago (385/386 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v5n-2383480 | kv3_pv_v5n | 5_2_route | 8.9 | last meaningful line 0.5 h ago (391/392 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t2-192114 | ot_s81sl_kv_leaf__t2 | 1_1_yosys_canonicalize | 1.6 | last meaningful line 0.2 h ago (793/793 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | s2close.queue | 10.3 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-2410798-0-digest | ot-rb-2410798-0-digest | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_svc_hi_dsdv_svc_rs__t4-2846429 | s2eco-dp_svc_hi_dsdv_svc_rs__t4 | - | 6.6 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-3773983 | ot_s81sl_leaf__t3 | 5_2_route | 6.1 | last meaningful line 1.0 h ago (346/347 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t69-2511466 | ot_s81sl_leaf__t69 | 5_2_route | 0.9 | last meaningful line 0.2 h ago (299/300 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1678514 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 4.0 | overflow best 0.302 last 0.4821 rows 147 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | kvlane_v7scan | kvlane_v7scan | scan | 0.6 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-1028646-4162 | 1028646 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-1437805-14455 | 1437805 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1899944-27244 | 1899944 | route | 1.0 | last meaningful line 0.1 h ago (305/305 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | otc-2176397-30754 | 2176397 | s2close.queue | 3.6 | last meaningful line 3.5 h ago (147/147 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | otc-2799290-1629 | 2799290 | s2close.queue | 2.9 | last meaningful line 2.8 h ago (175/175 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | otc-4161444-10569 | 4161444 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | otc-4171489-4370 | 4171489 | run | 2.0 | last meaningful line 0.1 h ago (12475/12476 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc9 | otc-590272-26860 | 590272 | drv | 0.1 | last meaningful line 0.0 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-902751-25997 | 902751 | route | 1.5 | last meaningful line 0.1 h ago (291/291 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-907127-16704 | 907127 | route | 1.5 | last meaningful line 0.3 h ago (294/294 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-647723 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 5.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_ctl-1238754 | s2eco-dp_hd_ctl | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-1893586 | s2eco-dp_hd_lep0N | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-937226 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-545979 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635942 | s2eco-dp_ot_s81sl_leaf__t3 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t73-2148636 | s2eco-dp_ot_s81sl_leaf__t73 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3149016 | s2eco-dp_slw_su_c | - | 5.7 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 4_1_cts | 11.9 | last meaningful line 3.3 h ago (8259/8259 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | s2close.queue | 31.2 | last meaningful line 2.5 h ago (4/4 lines) | YOUNG: evidence 6.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | abstract_exact | 31.5 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | s2close.queue | 31.2 | last meaningful line 2.7 h ago (4/4 lines) | YOUNG: evidence 7.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | s2close.queue | 31.7 | last meaningful line 2.3 h ago (3/3 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | ot-rb-2556280-0-digest | ot-rb-2556280-0-digest | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-1264755-23826 | 1264755 | 4_1_cts | 2.4 | repair_Violations best 344 last 344 rows 15 | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | otc-2177544-17862 | 2177544 | ctsgrt | 3.9 | repair_Violations best 6239 last 6247 rows 14 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | otc-3798881-31630 | 3798881 | 4_1_cts | 5.0 | repair_Violations best 6710 last 6710 rows 73 | YOUNG: evidence 5.0 h < 7.5 h |  |
| intel2 | otc-418096-19125 | 418096 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | otc-623122-4679 | 623122 | s2close.queue | 0.7 | last meaningful line 0.6 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_kv3_hg-1820595 | s2eco-dp_kv3_hg | s2close.queue | 1.8 | last meaningful line 1.8 h ago (1/1 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t75-3750394 | s2eco-dp_ot_s81sl_leaf__t75 | - | 1.0 |  | NO-DATA: no log found |  |
| intel2 | so_3758536_ff_36880 | so_3758536_ff_36880 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (3/3 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_3758536_tt_36880 | so_3758536_tt_36880 | s2close.queue | 1.2 | last meaningful line 1.1 h ago (3/3 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3582298 | col_h10_r2__t1 | 5_2_route | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-3587084 | col_h10_r2__t1 | 5_2_route | 5.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3717638 | s2eco-col_h9_r2__t1 | - | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pva119e808-3879579 | s2eco-col_h9_r2__t1 | - | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3348697 | s2eco-col_h9_r2__t1 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-4003640 | s2eco-col_h9_r2__t1 | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 5_2_route | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-697f40c9-951402 | 697f40c9 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-3159454 | s2eco-col_h9_r1__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 5_2_route | 11.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-39901 | col_h9_r0_p2__t1 | 5_1_grt | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | generate_abstract | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2394417 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r2__t1__cl774acf45__pve3ab90e7-4081387 | col_h9_r2__t1 | 5_2_route | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-3976413-24020 | 3976413 | generate_abstract | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r2__t1__cl774acf45__pvf8d9f9e5-2601840 | s2eco-col_h9_r2__t1 | - | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 19.2 | last meaningful line 1.0 h ago (449/450 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-2056972 | kv3_pc_v1 | abstract_exact | 8.7 | last meaningful line 1.8 h ago (5/5 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_2_route | 11.6 | drt_violations best 120327 last 120327 rows 1 | before-window best 120327, window best 120327 | PROGRESS: drt_violations: active iteration at 42586 < best completed total 120327 (in-iter |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 5_2_route | 9.9 | drt_violations best 234712 last 234712 rows 1 | before-window best 234712, window best 234712 | PROGRESS: drt_violations: active iteration at 73751 < best completed total 234712 (in-iter |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-3357771 | sle_ctl | 5_2_route | 9.2 | drt_violations best 231303 last 231303 rows 1 | before-window best 231303, window best 231303 | PROGRESS: drt_violations: active iteration at 167310 < best completed total 231303 (in-ite |  |
| epyc14 | otc-571162-7843 | 571162 | route | 7.4 | last meaningful line 0.2 h ago (365/365 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v12e-625816 | kv3_pv_v12e | 5_2_route | 8.3 | drt_violations best 101859 last 101859 rows 1 | before-window best 101859, window best 101859 | PROGRESS: drt_violations: active iteration at 25551 < best completed total 101859 (in-iter |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 16.2 | drt_violations best 57 last 57 rows 45 | before-window best 143829, window best 57 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 14.4 | grt_hold_TNS best 954771 last 954771 rows 24 | before-window best 1.11508e+06, window best 954771 | PROGRESS: grt_hold_TNS improved 14.4 % in window |  |
| epyc8 | dpkit-kv3_pv-2159824 | kv3_pv | 5_2_route | 8.1 | drt_violations best 77211 last 77211 rows 1 | before-window best 77211, window best 77211 | PROGRESS: drt_violations: active iteration at 55933 < best completed total 77211 (in-itera |  |
| epyc8 | dpkit-kv3_pv_v6ne-3148773 | kv3_pv_v6ne | 5_2_route | 8.7 | drt_violations best 97396 last 97396 rows 1 | PROGRESS: one drt_violations row and no baseline a window old: not a measurement of progre |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_2_route | 10.3 | drt_violations best 91866 last 91866 rows 1 | before-window best 91866, window best 91866 | PROGRESS: drt_violations: active iteration at 43364 < best completed total 91866 (in-itera |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 11.7 | drt_violations best 16 last 16 rows 35 | before-window best 257165, window best 16 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 11.9 | last meaningful line 0.4 h ago (492/492 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kit-3773722 | kit | 5_2_route | 6.1 | last meaningful line 1.5 h ago (319/320 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 3_5_place_dp | 10.6 | last meaningful line 6.5 h ago (85/85 lines) | PROGRESS: computing (1 cores), quiet 6.51 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 10.6 | last meaningful line 6.8 h ago (98/98 lines) | PROGRESS: computing (1 cores), quiet 6.77 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_5_place_dp | 10.6 | last meaningful line 8.5 h ago (72/72 lines) | PROGRESS: computing (1.02 cores), quiet 8.52 h < 12 h: silence is not a stall while the CP |  |
| intel2 | otc-577591-415 | 577591 | 3_5_place_dp | 6.6 | repair_Violations best 1.03505e+06 last 1.03505e+06 rows 41 | before-window best 2.65823e+06, window best 1.03505e+06 | PROGRESS: repair_Violations improved 61.1 % in window |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 38.6 |  | PAUSED: container cgroup is frozen |  |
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
