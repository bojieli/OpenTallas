# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 03:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 1, 'YOUNG': 103, 'NO-DATA': 20, 'KEEP': 8, 'PROGRESS': 13}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 45.2 | last meaningful line 23.6 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.6 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 30.8 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | NO-PROGRESS: drt_violations best 2109 vs 989 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-A decides; never au |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 23.4 | drt_violations best 4030 last 4030 rows 15 | before-window best 4147, window best 4030 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | ot-rb-360702-0-check | ot-rb-360702-0-check | check | 0.0 | last meaningful line 0.0 h ago (100/100 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1121799-17862 | 1121799 | w | 2.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | a3 | 2.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-177748-17139 | 177748 | a3 | 0.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1859381-2335 | 1859381 | w | 2.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-229645-15477 | 229645 | deck | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-248467-31830 | 248467 | a3 | 0.1 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3030502-31046 | 3030502 | deck | 1.2 | last meaningful line 1.2 h ago (1/1 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | otc-319290-21135 | 319290 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-363345-9214 | 363345 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc10 | otc-369944-21981 | 369944 | w | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-371126-2247 | 371126 | rb | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-53537-13521 | 53537 | a3 | 0.2 | last meaningful line 0.1 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 2.5 | last meaningful line 0.0 h ago (49/49 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 3.6 | drt_violations best 185159 last 185159 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2095449 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.5525 last 0.5525 rows 24 | YOUNG: stage 0.9 h < 1 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 152.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3021537-5987 | 3021537 | short | 0.5 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | otc-3058515-25289 | 3058515 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | otc-3058972-1449 | 3058972 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3059787-5733 | 3059787 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-3513858-19928 | 3513858 | asbuilt.yosys | 0.1 | last meaningful line -0.0 h ago (136803/136803 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3522233-27271 | 3522233 | asbuilt.yosys | 0.1 | last meaningful line 0.0 h ago (136796/136796 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3729866-13961 | 3729866 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3745298-6771 | 3745298 | short | 2.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-3745404-12885 | 3745404 | swap | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-4042303-8223 | 4042303 | short | 2.6 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-692611-13818 | 692611 | short | 2.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 4.1 | last meaningful line 4.0 h ago (19/19 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 3.9 |  | NO-DATA: no log found |  |
| epyc13 | so_3210228_short_d6c99ed358 | so_3210228_short_d6c99ed358 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3446746_short_14355a868a | so_3446746_short_14355a868a | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3650986_ff_48981 | so_3650986_ff_48981 | sta | 0.1 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | so_3650986_tt_48981 | so_3650986_tt_48981 | sta | 0.1 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1244648 | kv3_pv_v1n | 2_4_floorplan_pdn | 2.7 | last meaningful line 0.1 h ago (136/136 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_3_place_gp | 1.3 | overflow best 0.4673 last 0.4673 rows 18 | YOUNG: stage 0.8 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 0.8 | last meaningful line 0.0 h ago (1514/1514 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 151.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3953220-0-check | ot-rb-3953220-0-check | check | 0.3 | last meaningful line 0.0 h ago (393/393 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-1761113-17629 | 1761113 | short | 2.3 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-2239445-15750 | 2239445 | merged_28 | 1.8 | last meaningful line 0.0 h ago (344/344 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2482056-4848 | 2482056 | merged_2 | 1.6 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2717071-14528 | 2717071 | short | 1.4 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | otc-3247464-26426 | 3247464 | macros_only_19 | 0.9 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3657415-27275 | 3657415 | tiled | 0.5 | last meaningful line 0.0 h ago (85/85 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3768210-29767 | 3768210 | short | 0.4 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3793173-30085 | 3793173 | deck | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-3869845-2081 | 3869845 | tiled | 0.3 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3949312-5432 | 3949312 | ctl2_22342baf8789 | 0.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3987191-6783 | 3987191 | tiled | 0.2 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4129985-10485 | 4129985 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-775631-1776 | 775631 | short | 3.2 | last meaningful line 0.1 h ago (40/40 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc14 | so_2220758_ff_6267 | so_2220758_ff_6267 | sta | 1.8 | last meaningful line -0.0 h ago (72669/72669 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | so_2220758_tt_6267 | so_2220758_tt_6267 | sta | 1.8 | last meaningful line 0.5 h ago (6056/6056 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | so_2400963_ff_5623 | so_2400963_ff_5623 | sta | 1.7 | last meaningful line -0.0 h ago (55766/55766 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | so_2400963_tt_5623 | so_2400963_tt_5623 | sta | 1.7 | last meaningful line -0.0 h ago (60223/60223 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-3732126 | kv3_pv_v1 | rtl_lint_flat | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | logicfix-kv-facep | logicfix-kv-facep | prompt_kit | 2.4 | last meaningful line 2.3 h ago (38/38 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | ot-rb-3012040-0-check | ot-rb-3012040-0-check | check | 0.6 | last meaningful line 0.0 h ago (2647/2647 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-2451300-13159 | 2451300 | short | 1.1 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-3412158-31216 | 3412158 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-4047966-21824 | 4047966 | short | 2.9 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-903375-13455 | 903375 | short | 2.3 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.1 | last meaningful line 0.5 h ago (120/120 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 8.6 | last meaningful line 0.3 h ago (155/155 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8395 last 0.8395 rows 5 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 6.0 | last meaningful line 2.0 h ago (1475/1475 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc__293.76x267.84_-3648705 | kvcore-qkd_kvs_pcc__293.76x267.84_ | 5_1_grt | 2.8 | last meaningful line 0.3 h ago (880/1142 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-3295776 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | 5_2_route | 3.0 | drt_violations best 30524 last 30524 rows 1 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | ot-rb-1633168-0-check | ot-rb-1633168-0-check | check | 1.3 | last meaningful line 0.2 h ago (375594/375594 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | ot-rb-198019-0-check | ot-rb-198019-0-check | check | 2.3 | last meaningful line 0.2 h ago (338/338 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | ot-rb-3380994-2-check_gaps | ot-rb-3380994-2-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-3502226-0-check | ot-rb-3502226-0-check | check | 0.1 | last meaningful line 0.0 h ago (211/211 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3578928-0-check | ot-rb-3578928-0-check | check | 0.0 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-3604125-0-check | ot-rb-3604125-0-check | check | 0.0 | last meaningful line -0.0 h ago (97/97 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 3.1 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-3404533-16097 | 3404533 | chk | 0.2 | last meaningful line 0.1 h ago (197/197 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3415923-15766 | 3415923 | dk | 0.2 |  | NO-DATA: empty log |  |
| epyc8 | otc-3481061-24363 | 3481061 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3486652-26875 | 3486652 | deck | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3493773-27726 | 3493773 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3575145-4261 | 3575145 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3589590-505 | 3589590 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3595639-16313 | 3595639 | obs | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3795209-12996 | 3795209 | - | 2.7 |  | NO-DATA: no log found |  |
| epyc8 | otc-3955736-20392 | 3955736 | short | 2.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-4161036-29447 | 4161036 | short | 2.5 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | otc-526082-2626 | 526082 | deck | 2.1 | last meaningful line 0.5 h ago (75/75 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | otc-641225-31511 | 641225 | short | 2.0 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | sfcol3_diag_pv81a5dbf4 | sfcol3_diag_pv81a5dbf4 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_1642845_short_baf0542a19 | so_1642845_short_baf0542a19 | scan | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_1763529_short_87de3decb6 | so_1763529_short_87de3decb6 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_1773747_short_b4c927be33 | so_1773747_short_b4c927be33 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 5.2 | last meaningful line 5.1 h ago (4/4 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_4_place_resized | 3.7 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_2_route | 8.6 | drt_violations best 173377 last 173377 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_FF | 8.2 | last meaningful line 0.5 h ago (2213/2213 lines) | YOUNG: evidence 2.5 h < 6 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 2.3 | last meaningful line 0.2 h ago (411/412 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 5.1 | last meaningful line 0.7 h ago (1726/2739 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 54.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-2566587-0-check | ot-rb-2566587-0-check | check | 0.0 | last meaningful line 0.0 h ago (209/209 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-1588358-32062 | 1588358 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc9 | otc-2510375-9330 | 2510375 | plan4 | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | so_2460487_ff_79408 | so_2460487_ff_79408 | sta | 0.0 | last meaningful line 0.0 h ago (830/830 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_2460487_tt_79408 | so_2460487_tt_79408 | sta | 0.0 | last meaningful line 0.0 h ago (464/464 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ot-rb-4063496-0-check | ot-rb-4063496-0-check | check | 0.9 | last meaningful line 0.1 h ago (8098/8098 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | otc-1046361-27040 | 1046361 | parent | 0.1 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | otc-1075318-16815 | 1075318 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | sfcol3h-a22-2583136 | sfcol3h-a22 | route | 2.1 | last meaningful line 0.1 h ago (1514/1514 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 5_1_grt | 4.3 | last meaningful line 1.5 h ago (489/1508 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 6.4 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 152.7 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1586554-1-check | ot-rb-1586554-1-check | check | 0.2 | last meaningful line 0.1 h ago (283/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 0.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-1469613-254 | 1469613 | short | 0.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-1674200-19794 | 1674200 | deck | 0.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | otc-3590243-1948 | 3590243 | short | 2.8 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| intel3 | otc-3988764-784 | 3988764 | short | 2.4 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | otc-579285-20424 | 579285 | short | 1.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | so_1617022_ff_31041 | so_1617022_ff_31041 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | so_1617022_tt_31041 | so_1617022_tt_31041 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3044666 | s2eco-dp_col_h9_r0_p3__t1 | route | 1.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | sfcol3h-route-3468358 | sfcol3h-route | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-3103719 | s2eco-dp_col_h9_r0_p5__t1 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | sfcol3_diag_pv1a6ec9c2 | sfcol3_diag_pv1a6ec9c2 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p1__t1__pvf9acce4c-2773281 | s2eco-dp_col_h9_r0_p1__t1 | route | 4.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 4.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-scan5 | s81col-c3-pv0713a75a-1029543-scan5 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-3 | s81col-c3-pv8995e794-1885270 | route | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 9.1 | drt_violations best 277463 last 277463 rows 1 | before-window best 277463, window best 277463 | PROGRESS: drt_violations: active iteration at 91051 < best completed total 277463 (in-iter |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 5.6 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 7.1 | last meaningful line 5.0 h ago (646/646 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t1-833568 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 3.1 | repair_Violations best 0 last 0 rows 25 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 4_1_cts | 3.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 4_2_tapbal_grt | 3.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 4_1_cts | 3.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 4_1_cts | 3.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 6.2 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 11.1 | drt_violations best 39439 last 39439 rows 2 | before-window best 252235, window best 39439 | PROGRESS: drt_violations improved 84.4 % in window |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 21.4 | drt_violations best 39226 last 39226 rows 2 | before-window best 332331, window best 39226 | PROGRESS: drt_violations improved 88.2 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 6.8 | last meaningful line 1.2 h ago (1474/1475 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 28.4 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
