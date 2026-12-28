# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-28 03:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'GRT-LABEL': 1, 'YOUNG': 98, 'NO-DATA': 22, 'KEEP': 8, 'PROGRESS': 12}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 45.4 | last meaningful line 23.6 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 23.6 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 31.1 | drt_violations best 989 last 2109 rows 19 | before-window best 989, window best 2109 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 23.7 | drt_violations best 3990 last 3990 rows 16 | before-window best 4147, window best 3990 | R5 iteration 15 report: 2460 of | DRT-BOX-STALL: iteration 15 report: 2460 of 3990 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-2205436 | dsdv_slice_c1x_C__t5 | 5_1_grt | 4.5 | grt rounds 11 overflow 5:4523 -> 6:3031 -> 7:2160 -> 8:3153 -> 9:1712 -> 10:1274 | GRT-LABEL: DESIGN-FAIL: overflow 1274 at round 10 > 1000 |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-782791 | svc_lo_dsdv_svc_rs__t1 | 5_1_grt | 5.9 | last meaningful line 0.2 h ago (1702/1718 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc10 | ot-rb-529105-0-check | ot-rb-529105-0-check | check | 0.1 | last meaningful line 0.0 h ago (194305/194305 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | ot-rb-616975-0-check | ot-rb-616975-0-check | check | 0.1 | last meaningful line 0.0 h ago (217/217 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-1121799-17862 | 1121799 | short | 2.8 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-1764894-16223 | 1764894 | c | 2.4 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-1859381-2335 | 1859381 | short | 2.3 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-248467-31830 | 248467 | c | 0.3 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-319290-21135 | 319290 | short | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-363345-9214 | 363345 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-369944-21981 | 369944 | short | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-549265-7521 | 549265 | deck | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-682109-21349 | 682109 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ap-render-dpkit-dsdv_slice_c1x_C__t4-4179102-3767592 | ap-render-dpkit-dsdv_slice_c1x_C__t4-4179102 | dump | 0.2 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t4-4179102 | dsdv_slice_c1x_C__t4 | 5_2_route | 2.8 | last meaningful line 0.0 h ago (295/295 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 3.9 | drt_violations best 49124 last 49124 rows 2 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-2095449 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 1.3 | overflow best 0.3948 last 0.3948 rows 33 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc13 | funny_lalande | funny_lalande | w | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 152.9 |  | NO-DATA: no log found |  |
| epyc13 | otc-3021537-5987 | 3021537 | short | 0.7 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-3058515-25289 | 3058515 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3058972-1449 | 3058972 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3059787-5733 | 3059787 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-3513858-19928 | 3513858 | asbuilt.yosys | 0.4 | last meaningful line 0.1 h ago (242960/242960 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3522233-27271 | 3522233 | asbuilt.yosys | 0.4 | last meaningful line 0.1 h ago (242960/242960 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-3729866-13961 | 3729866 | apply | 0.3 | last meaningful line 0.2 h ago (30/30 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-3745298-6771 | 3745298 | short | 3.1 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-4087715-4207 | 4087715 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-4089194-26644 | 4089194 | dump_FF_min | 0.0 | last meaningful line -0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-692611-13818 | 692611 | short | 2.3 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | so_1508411_ff_99447 | so_1508411_ff_99447 | s2close.queue | 4.4 | last meaningful line 4.3 h ago (19/19 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | so_1508411_tt_99447 | so_1508411_tt_99447 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc13 | so_3650986_ff_48981 | so_3650986_ff_48981 | sta | 0.3 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_3650986_tt_48981 | so_3650986_tt_48981 | sta | 0.3 | last meaningful line 0.1 h ago (69/69 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | so_3792978_ff_54322 | so_3792978_ff_54322 | sta | 0.2 | last meaningful line 0.0 h ago (1236/1236 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3792978_tt_54322 | so_3792978_tt_54322 | sta | 0.2 | last meaningful line 0.0 h ago (582/582 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-1244648 | kv3_pv_v1n | 2_4_floorplan_pdn | 3.2 | last meaningful line 0.1 h ago (144/144 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2778157 | kv3_pv_v1n | 3_3_place_gp | 1.8 | overflow best 0.2977 last 0.3398 rows 65 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t4-3285037 | svc_lo_dsdv_svc_rs__t4 | 5_2_route | 1.3 | last meaningful line 0.2 h ago (1720/1720 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 152.3 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-3953220-3-check | ot-rb-3953220-3-check | check | 0.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1761113-17629 | 1761113 | short | 2.8 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-2239445-15750 | 2239445 | shorts | 2.3 |  | NO-DATA: empty log |  |
| epyc14 | otc-2482056-4848 | 2482056 | shorts | 2.1 |  | NO-DATA: empty log |  |
| epyc14 | otc-2717071-14528 | 2717071 | short | 1.9 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-3247464-26426 | 3247464 | merged_11 | 1.4 | last meaningful line 0.0 h ago (173/173 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3768210-29767 | 3768210 | short | 0.9 | last meaningful line 0.2 h ago (58/58 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-3793173-30085 | 3793173 | deck | 0.9 | last meaningful line 0.9 h ago (1/1 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-448369-4526 | 448369 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-589232-11627 | 589232 | deep | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-604538-32046 | 604538 | deep | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-775631-1776 | 775631 | short | 3.7 | last meaningful line 0.1 h ago (22/22 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc14 | otc-791861-32214 | 791861 | - | 3.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-96602-32015 | 96602 | tiled | 0.4 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | so_2220758_tt_6267 | so_2220758_tt_6267 | sta | 2.3 | last meaningful line 0.1 h ago (79581/79581 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | so_2400963_short_49e6b9e631 | so_2400963_short_49e6b9e631 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-3732126 | kv3_pv_v1 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-3720603 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (77/77 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | logicfix-kv-facep | logicfix-kv-facep | prompt_kit | 2.6 | last meaningful line 2.5 h ago (38/38 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | ot-rb-3012040-0-check | ot-rb-3012040-0-check | check | 0.9 | last meaningful line 0.1 h ago (2651/2651 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | ot-rb-3781247-1-check_digest | ot-rb-3781247-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2451300-13159 | 2451300 | gds | 1.3 | last meaningful line 0.7 h ago (2/2 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | otc-3875137-26833 | 3875137 | gds | 0.2 | last meaningful line 0.1 h ago (2/2 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-4026036-7351 | 4026036 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1917737 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 1.3 | last meaningful line 0.8 h ago (120/120 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3110886 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.7035 last 0.7035 rows 11 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3286780 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 6.2 | last meaningful line 0.1 h ago (1514/1526 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc__293.76x267.84_-3648705 | kvcore-qkd_kvs_pcc__293.76x267.84_ | 5_2_route | 3.0 | last meaningful line 0.0 h ago (251/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_-3295776 | kvcore-qkd_kvs_pcc_h_head_p__293.76x267.84_ | 6_report | 3.2 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-1633168-0-check | ot-rb-1633168-0-check | check | 1.6 | last meaningful line 0.1 h ago (375598/375598 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | ot-rb-198019-0-check | ot-rb-198019-0-check | check | 2.5 | last meaningful line 0.2 h ago (340/340 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | ot-rb-3862157-0-check | ot-rb-3862157-0-check | check | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3883119-0-check | ot-rb-3883119-0-check | check | 0.1 | last meaningful line 0.0 h ago (214/214 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | ot-rb-3903243-0-check | ot-rb-3903243-0-check | check | 0.0 | last meaningful line 0.0 h ago (195/195 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-3906175-0-check | ot-rb-3906175-0-check | check | 0.0 | last meaningful line 0.0 h ago (98/98 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3050742-27182 | 3050742 | short | 3.4 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-3404533-16097 | 3404533 | chk | 0.4 | last meaningful line 0.3 h ago (197/197 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | otc-3415923-15766 | 3415923 | dk | 0.4 |  | NO-DATA: empty log |  |
| epyc8 | otc-3628421-22473 | 3628421 | deck | 0.2 | last meaningful line 0.0 h ago (67/67 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-3765748-11931 | 3765748 | short | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3795209-12996 | 3795209 | - | 2.9 |  | NO-DATA: no log found |  |
| epyc8 | otc-3825364-29195 | 3825364 | deck | 0.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3830044-5431 | 3830044 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3883379-15651 | 3883379 | deck | 0.1 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-3955736-20392 | 3955736 | short | 2.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-4161036-29447 | 4161036 | short | 2.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-526082-2626 | 526082 | deck | 2.3 | last meaningful line 0.8 h ago (76/76 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | otc-641225-31511 | 641225 | short | 2.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | so_1763529_short_87de3decb6 | so_1763529_short_87de3decb6 | scan | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | so_1773747_short_b4c927be33 | so_1773747_short_b4c927be33 | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | acl-401358 | acl | s2close.queue | 5.5 | last meaningful line 5.3 h ago (4/4 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1n-2075242 | kv3_pv_v1n | 3_4_place_resized | 3.9 | last meaningful line 0.1 h ago (876/876 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 5_2_route | 8.9 | drt_violations best 173377 last 173377 rows 1 | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_FF | 8.4 | last meaningful line 0.8 h ago (2213/2213 lines) | YOUNG: evidence 2.7 h < 6 h |  |
| epyc9 | dpkit-street_stn__phy_br_eng__phy_hbm-15417 | street_stn__phy_br_eng__phy_hbm | 5_2_route | 2.6 | last meaningful line 0.5 h ago (411/412 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-503666 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 5.3 | last meaningful line 1.0 h ago (1726/2745 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 54.8 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-2934583-0-check | ot-rb-2934583-0-check | check | 0.0 | last meaningful line 0.0 h ago (94/94 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2851914-30096 | 2851914 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-2890783-16015 | 2890783 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-2936795-29224 | 2936795 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2169813_short_c15a18a1bc | so_2169813_short_c15a18a1bc | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_2883871_short_63d828927a | so_2883871_short_63d828927a | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | so_2904479_ff_6324 | so_2904479_ff_6324 | nominal | 0.0 |  | NO-DATA: empty log |  |
| epyc9 | so_2904479_tt_6324 | so_2904479_tt_6324 | nominal | 0.0 |  | NO-DATA: empty log |  |
| intel2 | ot-rb-4063496-0-check | ot-rb-4063496-0-check | check | 1.2 | last meaningful line 0.1 h ago (8102/8102 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | otc-1046361-27040 | 1046361 | deck_pin | 0.3 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-1430855-28195 | 1430855 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | sfcol3h-a22-2583136 | sfcol3h-a22 | route | 2.3 | last meaningful line 0.1 h ago (1518/1518 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t4-68985 | svc_lo_dsdv_svc_rs__t4 | 3_5_place_dp | 6.7 | last meaningful line 0.1 h ago (85/85 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1915358 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 0.4 | last meaningful line 0.1 h ago (66/66 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 152.9 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-1586554-2-check | ot-rb-1586554-2-check | check | 0.2 | last meaningful line 0.1 h ago (283/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | otc-1457955-4914 | 1457955 | short | 0.9 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-1469613-254 | 1469613 | short | 0.9 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-1674200-19794 | 1674200 | deck | 0.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3590243-1948 | 3590243 | short | 3.0 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-3988764-784 | 3988764 | short | 2.6 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | otc-579285-20424 | 579285 | short | 1.8 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | so_1617022_ff_31041 | so_1617022_ff_31041 | - | 0.7 |  | NO-DATA: no log found |  |
| intel3 | so_1617022_tt_31041 | so_1617022_tt_31041 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | prd-s2eco-dp_col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3044666 | s2eco-dp_col_h9_r0_p3__t1 | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | sfcol3h-route-3468358 | sfcol3h-route | - | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-3103719 | s2eco-dp_col_h9_r0_p5__t1 | route | 0.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | sfcol3_diag_pv1a6ec9c2 | sfcol3_diag_pv1a6ec9c2 | diag | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | sfcol3_diag_pv5b623e07 | sfcol3_diag_pv5b623e07 | diag | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3320603 | s2eco-dp_col_h9_r0_p2__t1 | route | 4.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-fit5 | s81col-c3-pv0713a75a-1029543-fit5 | core5 | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-3 | s81col-c3-pv8995e794-1885270 | route | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 9.4 | drt_violations best 277463 last 277463 rows 1 | before-window best 277463, window best 277463 | PROGRESS: drt_violations: active iteration at 63209 < best completed total 277463 (in-iter |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 7.4 | last meaningful line 5.3 h ago (646/646 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t13-2079185 | serdes__t13 | 4_1_cts | 3.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t14-2079247 | serdes__t14 | 4_2_tapbal_grt | 3.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t3-2079106 | serdes__t3 | 4_1_cts | 3.9 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-serdes__t4-2079147 | serdes__t4 | 4_1_cts | 3.9 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | postplace_setup | 8.8 | last meaningful line 0.2 h ago (42/42 lines) | PROGRESS: log still growing |  |
| epyc9 | S81-SLICE-rstbench-iqf400-3698080 | S81-SLICE-rstbench-iqf400 | 4_1_cts | 6.5 | repair_Violations best 0 last 0 rows 3 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 11.4 | drt_violations best 39439 last 39439 rows 2 | before-window best 252235, window best 39439 | PROGRESS: drt_violations improved 84.4 % in window |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 21.7 | drt_violations best 39226 last 39226 rows 2 | before-window best 332331, window best 39226 | PROGRESS: drt_violations improved 88.2 % in window |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 7.0 | last meaningful line 0.8 h ago (1476/1477 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 28.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
