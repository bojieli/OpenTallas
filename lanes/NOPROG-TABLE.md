# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-04 19:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 5, 'UNSIGNABLE': 3, 'GRT-LABEL': 7, 'YOUNG': 73, 'NO-DATA': 12, 'KEEP': 4, 'EXCLUDED': 1, 'PROGRESS': 33}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 37.6 | last meaningful line 17.7 h ago (287/1368 lines) | NO-PROGRESS: no new non-iteration log line for 17.7 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc13 | dpkit-ot_s81sl_leaf__t46-2461844 | ot_s81sl_leaf__t46 | 5_1_grt | 9.2 | grt rounds 2 overflow 5:47057 -> 10:46786 | UNSIGNABLE: GRT overflow flat: overflow 47057 at iteration 5 -> 46786 at iteration 10: flat  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 81.5 | drt_violations best 5 last 5 rows 48 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair_grt | 25.4 | repair_Violations best 3121 last 3134 rows 151 | UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -466.28 ps (< -300, gate TT >= -42); jo | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 5_1_grt | 23.1 | grt rounds 2 overflow 5:64283 -> 10:43399 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -396.75 ps (< -300, gate TT >= -42); job age 23 | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 71.7 | last meaningful line 8.9 h ago (1520/1520 lines) | NO-PROGRESS: no new non-iteration log line for 8.9 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 75.2 | last meaningful line 62.2 h ago (281/1377 lines) | NO-PROGRESS: no new non-iteration log line for 62.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 75.1 | last meaningful line 61.4 h ago (282/1366 lines) | NO-PROGRESS: no new non-iteration log line for 61.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-kv3_hg_v1p4-4169238 | kv3_hg_v1p4 | 5_1_grt | 14.5 | grt rounds 2 overflow 5:100600 -> 10:46252 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v1e-799568 | kv3_pv_v1e | 5_1_grt | 7.6 | grt rounds 2 overflow 5:90994 -> 10:69716 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | 5_1_grt | 24.6 | grt rounds 2 overflow 5:28441 -> 10:12571 | GRT-LABEL: DESIGN-FAIL: overflow 12571 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | 5_1_grt | 24.6 | grt rounds 2 overflow 5:87637 -> 10:50273 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-kv3_pv_v8e-1271073 | kv3_pv_v8e | 5_1_grt | 11.5 | grt rounds 2 overflow 5:71945 -> 10:50817 | GRT-LABEL: DESIGN-FAIL: overflow 50817 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | 5_1_grt | 33.9 | grt rounds 2 overflow 5:81270 -> 10:49296 | GRT-LABEL: DESIGN-FAIL: overflow 49296 at round 10 > 1000 |  |
| intel2 | dpkit-kv3_hg_v1__r88f4bfb40-2173353 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 19.1 | grt rounds 2 overflow 5:46307 -> 10:35324 | GRT-LABEL: DESIGN-FAIL: overflow 35324 at round 10 > 1000 |  |
| epyc10 | dpkit-kit-1501243 | kit | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-kit-1518294 | kit | 3_3_place_gp | 0.6 | overflow best 0.362 last 0.3634 rows 17 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kit-1523025 | kit | 3_5_place_dp | 0.5 | last meaningful line 0.0 h ago (93/93 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kit-1534553 | kit | 3_3_place_gp | 0.3 | overflow best 0.526 last 0.526 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kit-1542293 | kit | 3_1_place_gp_skip_io | 0.4 | overflow best 0.9965 last 0.9965 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc10 | dpkit-kit-1562439 | kit | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (5896/5896 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | dpkit-kit-1579650 | kit | 3_1_place_gp_skip_io | 0.3 | overflow best 0.6334 last 0.6334 rows 29 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-kit-1591325 | kit | 3_3_place_gp | 0.6 | overflow best 0.0989 last 0.0989 rows 43 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-kit-1601420 | kit | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-2972560 | sle_fw_v1 | 5_1_grt | 3.6 | last meaningful line 0.3 h ago (293/1899 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-436781 | sle_st_a_v1 | hat_gate_before_TT | 1.6 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-2498279 | slw_fe_v2 | 5_1_grt | 4.2 | repair_TNS best 44.45 last 44.45 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc10 | dpkit-slw_hc2__cla3497502__cl16607c7a-3265751 | slw_hc2 | 5_1_grt | 8.0 | grt_hold_TNS best 1.38667e+06 last 1.38667e+06 rows 2 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | so_1575576_pg_35024 | so_1575576_pg_35024 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-2161455 | col_h9_r0_p2__t1 | 5_2_route | 27.5 | drt_violations best 472394 last 472394 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc13 | otc-1161879-15036 | 1161879 | extract | 1.5 | last meaningful line 1.5 h ago (1/1 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | otc-2024038-8813 | 2024038 | extract | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2091806-25168 | 2091806 | extract | 0.6 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-2310832-31035 | 2310832 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | otc-2351278-22340 | 2351278 | extract | 0.4 | last meaningful line 0.4 h ago (1/1 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | otc-2374014-19533 | 2374014 | macros_only.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-2401675-28099 | 2401675 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-2404555-3830 | 2404555 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc13 | otc-2481843-32394 | 2481843 | extract | 0.3 | last meaningful line 0.2 h ago (2/2 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2535094-18992 | 2535094 | merged.clip | 0.2 |  | NO-DATA: empty log |  |
| epyc13 | otc-2537060-1034 | 2537060 | parent | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2698347-5215 | 2698347 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tool-hold2-t46 | tool-hold2-t46 | hat_gate_before_FF | 0.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | np-2169757 | np | - | 0.3 |  | NO-DATA: no log found |  |
| epyc2 | otc-2328987-24892 | 2328987 | signoff | 1.9 | last meaningful line 1.8 h ago (2/2 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc2 | otc-2551580-11706 | 2551580 | otrun_m8 | 0.2 | last meaningful line 0.0 h ago (24/24 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-2682929-18696 | 2682929 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc2 | tiles_tiles_r23_T_t17_18 | tiles_tiles_r23_T_t17_18 | drt | 0.1 | last meaningful line 0.0 h ago (219/219 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t20_20 | tiles_tiles_r23_T_t20_20 | drt | 0.0 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t21_18 | tiles_tiles_r23_T_t21_18 | drt | 0.1 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t24_4 | tiles_tiles_r23_T_t24_4 | drt | 0.0 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t26_20 | tiles_tiles_r23_T_t26_20 | drt | 0.0 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t27_18 | tiles_tiles_r23_T_t27_18 | drt | 0.1 | last meaningful line 0.0 h ago (215/215 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t2_18 | tiles_tiles_r23_T_t2_18 | drt | 0.1 | last meaningful line 0.0 h ago (272/272 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t5_4 | tiles_tiles_r23_T_t5_4 | drt | 0.0 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | unruffled_curran | unruffled_curran | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 5_1_grt | 22.1 | last meaningful line 0.0 h ago (1206/1206 lines) | YOUNG: evidence 0.3 h < 6 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | 5_2_route | 25.1 | drt_violations best 61713 last 61713 rows 3 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | 5_2_route | 25.6 | drt_violations best 313285 last 313285 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-3623301 | ot_s81_bftile__t1 | 5_2_route | 2.1 | drt_violations best 1110 last 1860 rows 34 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-1206084 | sle_ctl | hat_gate_before_TT | 15.3 | last meaningful line 0.0 h ago (42/42 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-3524467 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_2_route | 16.2 | drt_violations best 8912 last 8912 rows 1 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | kvcore-kv3_hgland_e__129.6x1520.64_-1256335 | kvcore-kv3_hgland_e__129.6x1520.64_ | 5_1_grt | 0.2 | repair_Remaining best 125 last 125 rows 18 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-route_-4021488 | kvcore-route_ | 5_1_grt | 1.7 | repair_Viol best 238 last 238 rows 188 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | kvcore-route_-961224 | kvcore-route_ | 5_1_grt | 0.5 | last meaningful line 0.0 h ago (384/390 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | prd-QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156-3946592 | QC-DRT-ECO-kv3_sys_c_kvsysc1203_eco_12050156 | 5_2_route | 1.8 | drt_violations best 753 last 753 rows 1 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 33.9 | last meaningful line 0.5 h ago (1296/2311 lines) | YOUNG: evidence 1.1 h < 6 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | 5_2_route | 25.6 | last meaningful line 0.2 h ago (1306/1307 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-516938 | col_h9_r1__t1 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (1279/1281 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvdc7d4221-823716 | col_h9_r2__t1 | 5_2_route | 12.1 | drt_violations best 23397 last 23397 rows 2 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-kit-3907666 | kit | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kit-3917984 | kit | 3_4_place_resized | 0.7 | last meaningful line 0.1 h ago (31/31 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kit-3924383 | kit | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kit-3936915 | kit | 3_3_place_gp | 0.7 | overflow best 0.3058 last 0.3058 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kit-4035194 | kit | 4_1_cts | 0.7 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-3589744 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (7984/7984 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1__r88f4bfb40-3589791 | kv3_hg_v1__r88f4bfb40 | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (8022/8022 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-cbn_q00__cl622f65d2-2816141 | cbn_q00 | 3_3_place_gp | 0.5 | overflow best 0.1521 last 0.1521 rows 36 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 5_2_route | 22.4 | last meaningful line 0.0 h ago (1162/1162 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-coll_core-3620064 | coll_core | postcts_gate_TT | 13.7 | last meaningful line -0.0 h ago (72072/72072 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-kit-2450763 | kit | 3_5_place_dp | 0.7 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kit-2553767 | kit | 3_3_place_gp | 0.5 | overflow best 0.532 last 0.532 rows 13 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-kit-2577513 | kit | 3_3_place_gp | 0.7 | overflow best 0.2926 last 0.2926 rows 27 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3-1968470 | kv3_pv_v3 | 5_1_grt | 19.5 | last meaningful line 0.8 h ago (286/1296 lines) | YOUNG: evidence 1.3 h < 6 h |  |
| epyc9 | tool-hold2-t74 | tool-hold2-t74 | hold_twoscene | 0.2 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-cbf_q00_s2-2327134 | cbf_q00_s2 | 3_3_place_gp | 0.7 | overflow best 0.1062 last 0.1062 rows 43 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | 5_1_grt | 28.1 | last meaningful line 2.2 h ago (1292/2319 lines) | YOUNG: evidence 3.0 h < 6 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | 5_2_route | 28.2 | last meaningful line 0.2 h ago (1297/1298 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-413828 | col_h9_r1__t1 | 5_2_route | 18.6 | last meaningful line 0.1 h ago (1286/1287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-kit-2261153 | kit | postplace_setup | 0.7 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel1 | dpkit-kv3_hgi_v8-150601 | kv3_hgi_v8 | 5_1_grt | 18.8 | last meaningful line 2.0 h ago (318/1327 lines) | YOUNG: evidence 2.7 h < 6 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 6_report | 21.8 | last meaningful line 0.2 h ago (152/152 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel1 | dpkit-sle_su_l1__cl5ea486db-1676305 | sle_su_l1 | 5_2_route | 9.6 | drt_violations best 31595 last 31595 rows 2 | YOUNG: evidence 3.5 h < 7.5 h |  |
| intel1 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-1236733 | slw_fe_v1 | 5_1_grt | 10.1 | last meaningful line 0.0 h ago (79/79 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel1 | so_2090755_pg_12126 | so_2090755_pg_12126 | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | dpkit-cbn_q01__cldd6ea846-1374674 | cbn_q01 | 5_2_route | 12.8 | drt_violations best 25838 last 25838 rows 3 | YOUNG: evidence 5.5 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pv8995e794-295740 | col_h9_r0_p5__t1 | pregrt_ff_hold | 7.2 | repair_TNS best 181195 last 181195 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-411884 | slw_fe_v1 | postcts_gate_TT | 13.0 | last meaningful line 0.0 h ago (1654/1654 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-1454262 | slw_fw_v1 | 6_report | 14.8 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_561414_pg_49092 | so_561414_pg_49092 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-sle_st_a_v2__pv4242de79-2245130 | sle_st_a_v2 | 5_2_route | 31.7 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/sle_st_a_v2__pv4242de79/attempt_3/	QC-FIX |  |
| epyc2 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-1913872 | col_h9_r1__t1 | 5_2_route | 15.2 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc7 | dpkit-hd_lep0N_w-969774 | hd_lep0N_w | 4_2_tapbal_grt | 0.5 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | 5_2_route | 33.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3389339 | col_h9_r1__t1 | 5_2_route | 18.9 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | 5_2_route | 26.6 | drt_violations best 5651 last 5651 rows 21 | before-window best 17657, window best 5651 | PROGRESS: drt_violations improved 68.0 % in window |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | 5_2_route | 29.5 | drt_violations best 4663 last 4663 rows 30 | before-window best 14855, window best 4663 | PROGRESS: drt_violations improved 68.6 % in window |  |
| epyc13 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a-2966795 | col_h9_r0_p3__t1 | 5_2_route | 29.3 | drt_violations best 176 last 177 rows 37 | before-window best 4386, window best 176 | PROGRESS: drt_violations improved 96.0 % in window |  |
| epyc13 | dpkit-serdes__t3-1274369 | serdes__t3 | 5_2_route | 38.6 | drt_violations best 94 last 94 rows 42 | before-window best 101, window best 94 | PROGRESS: drt_violations improved 6.9 % in window |  |
| epyc13 | dpkit-sle_hc0__cl05696ed1-3464062 | sle_hc0 | 5_2_route | 8.1 | drt_violations best 0 last 0 rows 6 | PROGRESS: drt_violations reached 0 |  |
| epyc13 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-1742232 | slw_st_a_v1 | 5_2_route | 20.9 | drt_violations best 6 last 6 rows 43 | before-window best 46, window best 6 | PROGRESS: drt_violations improved 87.0 % in window |  |
| epyc13 | dpkit-slw_su_l1__cla2a78701-1522223 | slw_su_l1 | 5_2_route | 14.9 | drt_violations best 1 last 1 rows 53 | before-window best 1132, window best 1 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | 5_2_route | 25.3 | drt_violations best 9173 last 9173 rows 13 | before-window best 46483, window best 9173 | PROGRESS: drt_violations improved 80.3 % in window |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | 5_2_route | 25.3 | drt_violations best 9173 last 9173 rows 13 | before-window best 46483, window best 9173 | PROGRESS: drt_violations improved 80.3 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | 5_2_route | 25.4 | drt_violations best 16899 last 16899 rows 9 | before-window best 189376, window best 16899 | PROGRESS: drt_violations improved 91.1 % in window |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | 5_2_route | 25.1 | drt_violations best 4939 last 4939 rows 17 | before-window best 43845, window best 4939 | PROGRESS: drt_violations improved 88.7 % in window |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 5_2_route | 24.7 | drt_violations best 15 last 15 rows 15 | before-window best 185879, window best 15 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_2_route | 22.8 | drt_violations best 3181 last 3181 rows 16 | before-window best 14217, window best 3181 | PROGRESS: drt_violations improved 77.6 % in window |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 33.9 | repair_TNS best 8912 last 8912 rows 10 | before-window best 9870.67, window best 8912 | PROGRESS: repair_TNS improved 9.7 % in window |  |
| epyc8 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-4173369 | col_h9_r0_p4__t1 | 5_1_grt | 14.5 | grt_overflow best 0 last 611 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | 5_2_route | 22.4 | drt_violations best 23509 last 23509 rows 4 | before-window best 188235, window best 23509 | PROGRESS: drt_violations improved 87.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | 5_2_route | 22.4 | drt_violations best 17657 last 17657 rows 7 | before-window best 188235, window best 17657 | PROGRESS: drt_violations improved 90.6 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-1053076 | col_h9_r1__t1 | 5_2_route | 7.4 | drt_violations best 25869 last 25869 rows 4 | before-window best 209909, window best 25869 | PROGRESS: drt_violations improved 87.7 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | 5_2_route | 25.0 | drt_violations best 17836 last 17836 rows 7 | before-window best 186938, window best 17836 | PROGRESS: drt_violations improved 90.5 % in window |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | 5_2_route | 24.9 | drt_violations best 17836 last 17836 rows 7 | before-window best 186938, window best 17836 | PROGRESS: drt_violations improved 90.5 % in window |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_2_route | 31.9 | drt_violations best 1133 last 1133 rows 13 | before-window best 179018, window best 1133 | PROGRESS: drt_violations improved 99.4 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | 5_2_route | 22.5 | drt_violations best 6836 last 6836 rows 13 | before-window best 186614, window best 6836 | PROGRESS: drt_violations improved 96.3 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | 5_2_route | 25.6 | drt_violations best 10481 last 10481 rows 12 | before-window best 63405, window best 10481 | PROGRESS: drt_violations improved 83.5 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | 5_2_route | 25.6 | drt_violations best 7106 last 7106 rows 16 | before-window best 16658, window best 7106 | PROGRESS: drt_violations improved 57.3 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvf82a6c28-2279244 | slw_st_a_v1 | 5_2_route | 19.3 | drt_violations best 46 last 46 rows 24 | before-window best 10093, window best 46 | PROGRESS: drt_violations improved 99.5 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_2_route | 32.8 | drt_violations best 20773 last 20773 rows 2 | before-window best 120026, window best 20773 | PROGRESS: drt_violations improved 82.7 % in window |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_2_route | 33.9 | drt_violations best 1201 last 1201 rows 4 | before-window best 119753, window best 1201 | PROGRESS: drt_violations improved 99.0 % in window |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | 5_2_route | 28.1 | drt_violations best 11559 last 11559 rows 2 | before-window best 80243, window best 11559 | PROGRESS: drt_violations improved 85.6 % in window |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | 5_2_route | 28.2 | drt_violations best 295045 last 295045 rows 1 | before-window best 295045, window best 295045 | PROGRESS: drt_violations: active iteration at 105798 < best completed total 295045 (in-ite |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_2_route | 33.8 | drt_violations best 125045 last 125045 rows 4 | before-window best 176733, window best 125045 | PROGRESS: drt_violations improved 29.2 % in window |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_2_route | 30.8 | drt_violations best 23021 last 23021 rows 4 | before-window best 331169, window best 23021 | PROGRESS: drt_violations improved 93.0 % in window |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_2_route | 30.8 | drt_violations best 8168 last 8168 rows 14 | before-window best 16899, window best 8168 | PROGRESS: drt_violations improved 51.7 % in window |  |
| intel2 | dpkit-serdes__t1__clb45db5be-2142807 | serdes__t1 | 5_2_route | 19.1 | drt_violations best 709 last 709 rows 14 | before-window best 125872, window best 709 | PROGRESS: drt_violations improved 99.4 % in window |  |
