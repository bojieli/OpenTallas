# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-03 23:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 10, 'GRT-STUCK': 1, 'GRT-LABEL': 16, 'NO-DATA': 44, 'YOUNG': 180, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 24}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-serdes__t15__cla3d02796-1080181 | serdes__t15 | 5_1_grt | 17.6 | repair_Viol best 362 last 362 rows 67 | before-window best 362, window best 362 | NO-PROGRESS: repair_Viol best 362 vs 362 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-138317 | col_h10_r0_p1__t1 | 5_1_grt | 65.2 | grt rounds 9 overflow 20:7563 -> 25:7290 -> 30:4352 -> 35:4047 -> 40:4454 -> 45:4375 | GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -> 45:4375; best 4375 | REPORT-ONLY: lane-own kit (S81-COLROUTE-R0 decides |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3740427 | col_h9_r1__t1 | 5_2_route | 61.5 | drt_violations best 5 last 5 rows 45 | before-window best 5, window best - | NO-PROGRESS: no new drt_violations row in 6 h | REPORT-ONLY: lane-own kit (S81-COLROUTE-HOPS decid |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2475521 | col_h9_r0_p2__t1 | 5_2_route | 61.1 | drt_violations best 4 last 4 rows 56 | before-window best 4, window best 4 | NO-PROGRESS: drt_violations best 4 vs 4 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| epyc9 | drdfull_u1_s81_c085_drt | drdfull_u1_s81_c085_drt | drt | 51.7 | last meaningful line 20.5 h ago (1516/1516 lines) | NO-PROGRESS: no new non-iteration log line for 20.5 h | REPORT-ONLY: lane-own kit (DIE-ROUTE-1130 decides; |
| intel2 | dpkit-serdes__t12-1999825 | serdes__t12 | 5_2_route | 55.2 | drt_violations best 4307 last 6818 rows 22 | before-window best 4307, window best 6818 | NO-PROGRESS: drt_violations best 6818 vs 4307 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t15__cla3d02796-1974965 | serdes__t15 | 5_1_grt | 55.2 | last meaningful line 27.4 h ago (288/1372 lines) | NO-PROGRESS: no new non-iteration log line for 27.4 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t2-1975839 | serdes__t2 | 5_1_grt | 55.2 | last meaningful line 46.2 h ago (281/1370 lines) | NO-PROGRESS: no new non-iteration log line for 46.2 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-serdes__t4-2091857 | serdes__t4 | 5_1_grt | 55.1 | last meaningful line 45.5 h ago (282/1358 lines) | NO-PROGRESS: no new non-iteration log line for 45.5 h | REPORT-ONLY: lane-own kit (S81-SERDES decides; nev |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-3121679 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 58.2 | last meaningful line 20.7 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t6-3797706 | svc_hi_dsdv_svc_rs__t6 | 3_5_place_dp | 58.1 | last meaningful line 20.7 h ago (49/49 lines) | NO-PROGRESS: no new non-iteration log line for 20.7 h | REPORT-ONLY: lane-own kit (S81-SVC decides; never  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2565707 | col_h9_r0_p3__t1 | 5_1_grt | 10.5 | grt rounds 4 overflow 5:110121 -> 10:2199 -> 15:1863 -> 20:1845 | GRT-LABEL: DESIGN-FAIL: overflow 2199 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v1__cl141fc26e-2949164 | kv3_hgi_v1 | 5_1_grt | 6.9 | grt rounds 2 overflow 5:90144 -> 10:76888 | GRT-LABEL: DESIGN-FAIL: overflow 76888 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hgi_v3-3119853 | kv3_hgi_v3 | 5_1_grt | 6.7 | grt rounds 2 overflow 5:51321 -> 10:23529 | GRT-LABEL: DESIGN-FAIL: overflow 23529 at round 10 > 1000 |  |
| epyc2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2310915 | col_h9_r0_p3__t1 | 5_1_grt | 32.8 | grt rounds 7 overflow 10:8010 -> 15:6250 -> 20:5918 -> 25:5631 -> 30:4247 -> 35:4070 | GRT-LABEL: DESIGN-FAIL: overflow 8010 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1__r88f4bfb40-1022862 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 15.9 | grt rounds 2 overflow 5:43400 -> 10:35001 | GRT-LABEL: DESIGN-FAIL: overflow 35001 at round 10 > 1000 |  |
| epyc2 | dpkit-kv3_hg_v1p6-892572 | kv3_hg_v1p6 | 5_1_grt | 20.6 | grt rounds 2 overflow 5:69770 -> 10:49080 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc7 | dpkit-kv3_pv_v8-4095288 | kv3_pv_v8 | 5_1_grt | 5.1 | grt rounds 2 overflow 5:45170 -> 10:22422 | GRT-LABEL: DESIGN-FAIL: overflow 22422 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97-1338446 | col_h10_r0_p1__t1 | 5_1_grt | 13.9 | grt rounds 2 overflow 5:116465 -> 10:2961 | GRT-LABEL: DESIGN-FAIL: overflow 2961 at round 10 > 1000 |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1185447 | col_h9_r0_p3__t1 | 5_1_grt | 16.9 | grt rounds 5 overflow 5:106268 -> 10:3579 -> 15:2526 -> 20:2383 -> 25:1999 | GRT-LABEL: DESIGN-FAIL: overflow 3579 at round 10 > 1000 |  |
| epyc8 | dpkit-kv3_hgi_v5-891161 | kv3_hgi_v5 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:71802 -> 10:65462 | GRT-LABEL: DESIGN-FAIL: overflow 65462 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2797012 | kv3_hgi_v2 | 5_1_grt | 5.7 | grt rounds 2 overflow 5:20874 -> 10:14633 | GRT-LABEL: DESIGN-FAIL: overflow 14633 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_hgi_v6-2007911 | kv3_hgi_v6 | 5_1_grt | 12.9 | grt rounds 2 overflow 5:44863 -> 10:35774 | GRT-LABEL: DESIGN-FAIL: overflow 35774 at round 10 > 1000 |  |
| epyc9 | dpkit-kv3_pve-3932480 | kv3_pve | 5_1_grt | 11.8 | grt rounds 2 overflow 5:58162 -> 10:42367 | GRT-LABEL: DESIGN-FAIL: overflow 42367 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv-1907360 | kv3_pv | 5_1_grt | 13.8 | grt rounds 2 overflow 5:33183 -> 10:31511 | GRT-LABEL: DESIGN-FAIL: overflow 31511 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v6e-2504111 | kv3_pv_v6e | 5_1_grt | 12.8 | grt rounds 2 overflow 5:58655 -> 10:45412 | GRT-LABEL: DESIGN-FAIL: overflow 45412 at round 10 > 1000 |  |
| intel1 | dpkit-kv3_pv_v8e-2873944 | kv3_pv_v8e | 5_1_grt | 11.1 | grt rounds 2 overflow 5:89887 -> 10:59215 | GRT-LABEL: DESIGN-FAIL: overflow 59215 at round 10 > 1000 |  |
| epyc10 | acl-2337504 | acl | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | acl-2874854 | acl | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | acl-2895977 | acl | - | 0.0 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2357628 | col_h10_r0_p4__t1 | 5_1_grt | 10.7 | last meaningful line 5.0 h ago (1287/2325 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3272929 | col_h10_r1__t1 | 5_1_grt | 6.6 | repair_Remaining best 170514 last 170514 rows 37 | YOUNG: stage 0.9 h < 1 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pve28d14fa-3066939 | col_h10_r1__t1 | pregrt_ff_hold | 6.8 | repair_TNS best 132111 last 132111 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv110cabb8-3488188 | col_h9_r0_p3__t1 | 5_1_grt | 6.5 | last meaningful line 0.0 h ago (1164/1164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-2425023 | col_h9_r0_p3__t1 | 5_1_grt | 10.6 | last meaningful line 0.0 h ago (55/55 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2792101 | col_h9_r0_p4__t1 | pregrt_ff_hold | 3.7 | repair_TNS best 123184 last 123184 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-4174932 | col_h9_r0_p4__t1 | 5_1_grt | 9.2 | repair_Remaining best 76764 last 76764 rows 159 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv047ea3b3-2994673 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 179482 last 179482 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv15cef3f7-3027340 | col_h9_r1__t1 | pregrt_ff_hold | 3.6 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1046449 | col_h9_r1__t1 | 5_1_grt | 8.3 | last meaningful line 0.0 h ago (1171/1171 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3359163 | col_h9_r1__t1 | pregrt_ff_hold | 6.6 | repair_TNS best 263529 last 263529 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-3490826 | col_h9_r2__t1 | 5_2_route | 6.5 | last meaningful line 0.0 h ago (1275/1275 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v2__cle0015330-3237009 | kv3_hgi_v2 | 5_2_route | 6.6 | last meaningful line 0.2 h ago (275/276 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-107941 | kv3_pv_v1 | tt_setup_repair | 5.8 | repair_TNS best 3857.44 last 3857.44 rows 864 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v5ne-3479826 | kv3_pv_v5ne | tt_setup_repair | 6.5 | repair_TNS best 167.067 last 167.067 rows 421 | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v6ne-3200932 | kv3_pv_v6ne | 5_1_grt | 6.7 | last meaningful line 1.0 h ago (285/1293 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | dpkit-serdes__t16-1147578 | serdes__t16 | abstract_exact | 17.5 | last meaningful line 0.4 h ago (7/7 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-sle_fw_v1__clf58b4dfb-3832581 | sle_fw_v1 | tt_setup_repair_grt | 9.4 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-slw_fe_v2__cle312294d-3714565 | slw_fe_v2 | 5_1_grt | 9.5 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | dpkit-slw_fw_v3-1449032 | slw_fw_v3 | 5_2_route | 14.7 | drt_violations best 65381 last 65381 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | drt0255-full_ot6_on-651610 | drt0255-full_ot6_on | eco2 | 1.8 | last meaningful line 0.2 h ago (1264/1264 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | eco2-base-1344787 | eco2-base | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | fundclk_qchead_cbn_q00__cl622f65d2_2794309 | fundclk_qchead_cbn_q00 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2824842-29520 | 2824842 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | dpkit-col_h10_r0_p1__t1__cl911743eb-3591398 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 5.3 | last meaningful line 3.5 h ago (72/101 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv775e5cef-2213199 | col_h9_r0_p4__t1 | 5_2_route | 15.5 | last meaningful line 0.5 h ago (1294/1295 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-3714414 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11c696bc-2305344 | col_h9_r1__t1 | tt_setup_repair | 4.4 | repair_TNS best 56768.6 last 56768.6 rows 520 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5ffbfb8b-3720358 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 233196 last 233196 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2307853 | col_h9_r1__t1 | tt_setup_repair | 4.4 | repair_TNS best 27743.1 last 27743.1 rows 445 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3718946 | col_h9_r1__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 172512 last 172512 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-3203429 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc2 | dpkit-hd_serdes-3536062 | hd_serdes | 5_1_grt | 5.3 | repair_TNS best 5110.52 last 5110.52 rows 4 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc2 | dpkit-kv3_hgi_v8-2472965 | kv3_hgi_v8 | 5_1_grt | 5.6 | last meaningful line 2.8 h ago (314/1321 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc2 | dpkit-kv3_pv_v12e-1086962 | kv3_pv_v12e | pregrt_ff_hold | 15.9 | repair_TNS best 70110.3 last 70110.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-27553 | slw_fe_v1 | 4_1_cts | 5.1 | last meaningful line 0.1 h ago (9066/9066 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc2 | dtrial-psm-2267576 | dtrial-psm | driver | 0.8 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dtrial-psm-2299733 | dtrial-psm | driver | 0.8 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | dtrial-psm-2414172 | dtrial-psm | driver | 0.7 | last meaningful line 0.5 h ago (7/7 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc2 | fundclk_qchead_hd_host_e_112625 | fundclk_qchead_hd_host_e_112625 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc2 | headfd-pg-pdn | headfd-pg-pdn | pdn_only | 2.2 | last meaningful line 0.0 h ago (448/448 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc2 | otc-111843-28019 | 111843 | a83a70c2f69d | 0.0 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-1519622-1247 | 1519622 | a83a70c2f69d | 1.1 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-1633195-29669 | 1633195 | a83a70c2f69d | 1.0 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-166802-31369 | 166802 | a83a70c2f69d | 0.0 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc2 | otc-1669131-31212 | 1669131 | a83a70c2f69d | 1.0 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-2801108-3960 | 2801108 | a83a70c2f69d | 0.6 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-2959003-26119 | 2959003 | a83a70c2f69d | 0.5 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3011299-15486 | 3011299 | a83a70c2f69d | 0.5 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3213598-2144 | 3213598 | a83a70c2f69d | 0.4 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3220614-27916 | 3220614 | a83a70c2f69d | 0.4 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3623957-20971 | 3623957 | a83a70c2f69d | 0.3 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3704041-8567 | 3704041 | a83a70c2f69d | 0.2 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3747751-13809 | 3747751 | a83a70c2f69d | 0.2 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3811154-6697 | 3811154 | a83a70c2f69d | 0.2 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3811185-28716 | 3811185 | a83a70c2f69d | 0.2 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3863871-29510 | 3863871 | a83a70c2f69d | 0.2 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | otc-3980738-24172 | 3980738 | a83a70c2f69d | 0.1 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | otc-4183132-6751 | 4183132 | a83a70c2f69d | 0.1 | last meaningful line 0.0 h ago (164/164 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc2 | so_1305626_pg_12471 | so_1305626_pg_12471 | pg_check | 0.8 | last meaningful line 0.3 h ago (2013/2013 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t14_2 | tiles_tiles_r23_T_t14_2 | drt | 0.6 | last meaningful line 0.0 h ago (533/533 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_11 | tiles_tiles_r23_T_t15_11 | drt | 0.2 | last meaningful line 0.0 h ago (299/299 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_12 | tiles_tiles_r23_T_t15_12 | drt | 0.3 | last meaningful line 0.0 h ago (291/291 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_3 | tiles_tiles_r23_T_t15_3 | drt | 0.3 | last meaningful line 0.0 h ago (367/367 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t15_5 | tiles_tiles_r23_T_t15_5 | drt | 0.4 | last meaningful line 0.0 h ago (298/298 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t25_2 | tiles_tiles_r23_T_t25_2 | drt | 0.9 | last meaningful line 0.0 h ago (630/630 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t3_2 | tiles_tiles_r23_T_t3_2 | drt | 1.6 | last meaningful line 0.1 h ago (539/539 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc2 | tiles_tiles_r23_T_t4_3 | tiles_tiles_r23_T_t4_3 | drt | 0.4 | last meaningful line 0.0 h ago (414/414 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | diecomp-vss-pdn | diecomp-vss-pdn | vss_before | 0.1 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-4168697 | col_h10_r0_p1__t1 | 4_1_cts | 2.1 | last meaningful line 0.1 h ago (9061/9061 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-252134 | col_h10_r0_p1__t1 | 4_1_cts | 1.9 | last meaningful line 0.0 h ago (8879/8879 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2922839 | col_h10_r0_p4__t1 | pregrt_ff_hold | 2.9 | repair_TNS best 106780 last 106780 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-4175519 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.1 | last meaningful line 0.0 h ago (73/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-4077115 | col_h9_r0_p4__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 171204 last 171204 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-4141892 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 181195 last 181195 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-2848801 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-4166529 | col_h9_r0_p5__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 55288.6 last 55288.6 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-4010963 | col_h9_r1__t1 | pregrt_ff_hold | 5.2 | repair_TNS best 168182 last 168182 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-3472290 | col_h9_r1__t1 | pregrt_ff_hold | 5.4 | repair_TNS best 233196 last 233196 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-4116055 | col_h9_r1__t1 | pregrt_ff_hold | 5.1 | repair_TNS best 81233.5 last 81233.5 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-2026615 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 161055 last 161055 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv7c30fd4e-2028762 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 133648 last 133648 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pv9cc104a8-2028120 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvaa9a1324-2009315 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb11188eb-701913 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 213821 last 213821 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2032774 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 230321 last 230321 rows 1 | YOUNG: evidence 1.2 h < 2.5 h |  |
| epyc7 | dpkit-col_h9_r2__t1__clce45cab5__pvd60e699f-2031075 | col_h9_r2__t1 | pregrt_ff_hold | 3.5 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc7 | dpkit-hd_host_w-4026470 | hd_host_w | 5_1_grt | 2.2 | last meaningful line 0.0 h ago (2032/2058 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-hd_spn-4182931 | hd_spn | hat_gate_after_TT | 2.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-hd_tile-3805738 | hd_tile | 5_2_route | 2.4 | last meaningful line 0.0 h ago (249/249 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hg-4077108 | kv3_hg | 5_1_grt | 5.1 | last meaningful line 1.3 h ago (311/1319 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v7e-1579911 | kv3_pv_v7e | 4_1_cts | 1.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_sys_c-1929075 | kv3_sys_c | 5_2_route | 3.6 | last meaningful line 0.5 h ago (1273/1274 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81_bftile__t1-3049449 | ot_s81_bftile__t1 | tt_setup_measure | 0.1 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t15__cla2127225-3176330 | serdes__t15 | 5_1_grt | 5.5 | last meaningful line 0.0 h ago (162/162 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-2482535 | sle_ctl | 2_1_floorplan | 0.4 | repair_Viol best 2599 last 2599 rows 1166 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-sle_st_a_v2__pv30dda31f__pv88773f93-3224980 | sle_st_a_v2 | 5_1_grt | 2.8 | last meaningful line 0.0 h ago (165/165 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_c-2590597 | sle_su_c | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (147/147 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-sle_su_l1__cl5ea486db-2155558 | sle_su_l1 | 3_3_place_gp | 0.7 | overflow best 0.2012 last 0.2012 rows 41 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2303135 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 5.9 | overflow best 0.2983 last 0.4501 rows 1065 | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc7 | drcabort-control-2754376 | drcabort-control | route | 0.3 | last meaningful line 0.0 h ago (121/121 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | drcabort-keepout-2757748 | drcabort-keepout | route | 0.3 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | drcabort-router-3074851 | drcabort-router | route | 0.1 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | drdfull_u1_kv_c0d7_drt | drdfull_u1_kv_c0d7_drt | - | 51.6 |  | NO-DATA: no log found |  |
| epyc7 | eco2-base-1762506 | eco2-base | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | fundclk-kvc-kv3_pv_v2n-3216848 | fundclk-kvc-kv3_pv_v2n | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | kvcore-kv3_hgcol_ea__319.68x1520.64_-2944029 | kvcore-kv3_hgcol_ea__319.68x1520.64_ | 3_3_place_gp | 0.2 | overflow best 0.4874 last 0.4874 rows 13 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-kv3_hgcol_ea__319.68x1520.64_-2944502 | kvcore-kv3_hgcol_ea__319.68x1520.64_ | 3_3_place_gp | 0.2 | overflow best 0.468 last 0.4734 rows 7 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-kv3_hgcol_ec__319.68x1520.64_-2943208 | kvcore-kv3_hgcol_ec__319.68x1520.64_ | 3_3_place_gp | 0.2 | overflow best 0.4441 last 0.4441 rows 5 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-kv3_hgcol_ec__319.68x1520.64_-2943440 | kvcore-kv3_hgcol_ec__319.68x1520.64_ | 3_3_place_gp | 0.2 | overflow best 0.4902 last 0.4902 rows 9 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | kvcore-kv3_hgcol_o__319.68x1520.64_-2946074 | kvcore-kv3_hgcol_o__319.68x1520.64_ | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (170/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | mc1_t12_wi_tt | mc1_t12_wi_tt | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2528786-2650 | 2528786 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-2973694-13758 | 2973694 | dump | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3196410-29363 | 3196410 | seed | 0.0 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | qcfix-slwfe-place | qcfix-slwfe-place | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (135/135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | zw_col_h9_r0_p6__t1__pv0012ba28 | zw_col_h9_r0_p6__t1 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-1338216 | col_h10_r0_p1__t1 | 5_1_grt | 13.9 | last meaningful line 0.2 h ago (1181/1181 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r0_p4__t1__pvc9270d09-970786 | col_h10_r0_p4__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 107376 last 107376 rows 1 | YOUNG: evidence 1.3 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-835968 | col_h10_r1__t1 | 4_2_tapbal_grt | 4.9 | last meaningful line 3.3 h ago (70/120 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1697586 | col_h10_r1__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 109713 last 109713 rows 1 | YOUNG: evidence 1.4 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-571319 | col_h10_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 101651 last 101651 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-606450 | col_h10_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 101651 last 101651 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3454419 | col_h10_r2__t1 | 5_2_route | 13.1 | drt_violations best 75553 last 75553 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1039337 | col_h9_r0_p5__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 172405 last 172405 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvee6f8140-2713401 | col_h9_r0_p5__t1 | tt_setup_repair | 5.6 | repair_TNS best 17789.5 last 17789.5 rows 162 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r0_p6__t1__pv0012ba28-927736 | col_h9_r0_p6__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 108794 last 108794 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2ec9c8a9-2792647 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 119837 last 119837 rows 181 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2786714 | col_h9_r1__t1 | tt_setup_repair | 2.4 | repair_TNS best 100773 last 100773 rows 228 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv5bdf9f51-2687254 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 37154.9 last 37154.9 rows 269 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-2167318 | col_h9_r1__t1 | pregrt_ff_hold | 5.8 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.7 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-573780 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 185946 last 185946 rows 1 | YOUNG: evidence 1.0 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-606550 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-835162 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-812799 | col_h9_r1__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 148075 last 148075 rows 1 | YOUNG: evidence 1.5 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf0595d0f-2148386 | col_h9_r2__t1 | 5_1_grt | 5.8 | repair_Remaining best 19458 last 19458 rows 129 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-1022444 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 37013.9 last 37013.9 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv2833ee2b-1010651 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 11527.3 last 11527.3 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv7a260fc0-3590955 | col_h9_r2__t1 | 5_2_route | 11.6 | drt_violations best 114299 last 114299 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1662603 | col_h9_r2__t1 | pregrt_ff_hold | 4.6 | repair_TNS best 162002 last 162002 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-598208 | col_h9_r2__t1 | pregrt_ff_hold | 5.0 | repair_TNS best 162002 last 162002 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvb7e88dd2-756694 | col_h9_r2__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 162002 last 162002 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pve0bffaf8-770920 | col_h9_r2__t1 | pregrt_ff_hold | 4.9 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.9 h < 2.5 h |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvf9c773d5-1030541 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 213821 last 213821 rows 1 | YOUNG: evidence 1.8 h < 2.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r81da466fe-1783415 | kv3_hg_v1p3__r81da466fe | tt_setup_repair | 4.6 | repair_Violations best 6683 last 6683 rows 58 | YOUNG: stage 0.9 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p3__r838481cd7-2309862 | kv3_hg_v1p3__r838481cd7 | pregrt_ff_hold | 5.7 | repair_Violations best 3911 last 3911 rows 44 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_hg_v1p5-3469373 | kv3_hg_v1p5 | tt_setup_repair | 5.4 | repair_Violations best 5226 last 5226 rows 111 | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v1p6-1820094 | kv3_hg_v1p6 | 5_1_grt | 7.2 | last meaningful line 1.5 h ago (318/1326 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v3-1736884 | kv3_hgi_v3 | 5_1_grt | 4.6 | last meaningful line 0.3 h ago (304/1309 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-3869920 | kv3_pc_v1 | 3_5_place_dp | 5.2 | last meaningful line 1.5 h ago (78/78 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-3798752 | kv3_pc_v1 | 3_5_place_dp | 5.3 | last meaningful line 1.5 h ago (67/67 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-2298988 | kv3_pc_v1 | 3_5_place_dp | 5.7 | last meaningful line 1.8 h ago (66/66 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v1e-2665055 | kv3_pv_v1e | tt_setup_repair | 2.5 | repair_Remaining best 96627 last 96627 rows 241 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-kv3_pv_v2-1793570 | kv3_pv_v2 | tt_setup_repair | 4.6 | repair_TNS best 546434 last 546434 rows 7 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-native59-1304456 | native59 | 5_2_route | 13.9 | last meaningful line 0.4 h ago (269/270 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl05696ed1-2878505 | sle_hc0 | 5_2_route | 13.3 | last meaningful line 0.0 h ago (285/286 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304-3533015 | sle_hc0 | postcts_gate_TT | 13.0 | last meaningful line -0.0 h ago (69528/69528 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v1__cl989804f6__cled3c1d7b-3245223 | sle_st_a_v1 | 5_2_route | 13.2 | drt_violations best 65 last 65 rows 11 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc8 | dpkit-sle_st_a_v2__pv30dda31f__pvd2ec7769-2376041 | sle_st_a_v2 | 5_2_route | 5.7 | last meaningful line 0.0 h ago (266/266 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_stm_v1__cl27746664-3289206 | sle_stm_v1 | 5_2_route | 13.1 | last meaningful line 0.5 h ago (288/289 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc8 | dpkit-slw_fw_v1__clf51c11d8__cl592e3d37-2324798 | slw_fw_v1 | 4_1_cts | 5.7 | last meaningful line 0.2 h ago (6009/6009 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2300484 | svc_hi_dsdv_svc_rs__t3_rs | 3_5_place_dp | 5.7 | last meaningful line 3.3 h ago (83/83 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | eco2-v4-2642161 | eco2-v4 | - | 5.6 |  | NO-DATA: no log found |  |
| epyc8 | fc_s81_leaf__t12_ff_4047572 | fc_s81_leaf__t12_ff_4047572 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | fc_s81_leaf__t12_tt_4047572 | fc_s81_leaf__t12_tt_4047572 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | fundclk_qchead_slw_su_c__cl92142dac_3701097 | fundclk_qchead_slw_su_c | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-col_h10_r0_p4__t1__pv5b623e07-2892957 | col_h10_r0_p4__t1 | tt_setup_repair | 2.4 | repair_TNS best 291.729 last 291.729 rows 89 | YOUNG: stage 0.3 h < 1 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv69c7e9a6-3995169 | col_h10_r1__t1 | 5_1_grt | 9.3 | last meaningful line 0.5 h ago (1285/2305 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv6a7ae122-2775196 | col_h10_r1__t1 | tt_setup_repair | 2.6 | repair_TNS best 34860.4 last 34860.4 rows 335 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvec003743-2775215 | col_h10_r2__t1 | pregrt_ff_hold | 2.6 | repair_TNS best 64161.7 last 64161.7 rows 1 | YOUNG: evidence 1.1 h < 2.5 h |  |
| epyc9 | dpkit-col_h10_r2__t1__cl99efd374__pv7a8a5452-964579 | col_h10_r2__t1 | 5_2_route | 8.8 | last meaningful line 0.0 h ago (1275/1276 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-2898598 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 2.4 | last meaningful line 0.1 h ago (105/105 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-3738937 | col_h9_r0_p2__t1 | 5_1_grt | 11.9 | last meaningful line 3.5 h ago (1288/2316 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv291547b4-3693358 | col_h9_r0_p2__t1 | 5_1_grt | 9.5 | last meaningful line 0.7 h ago (1288/2299 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv11dcdcd2-2885860 | col_h9_r1__t1 | tt_setup_repair | 2.5 | repair_TNS best 29450.5 last 29450.5 rows 377 | YOUNG: stage 0.7 h < 1 h |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2812465 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 263529 last 263529 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-145715 | col_h9_r1__t1 | 5_1_grt | 9.2 | last meaningful line 0.0 h ago (1170/1170 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-2814666 | col_h9_r1__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 148075 last 148075 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r2__t1__clb8d86cd5__pv982ec12c-2954687 | col_h9_r2__t1 | hat_gate_before_FF | 5.6 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvf079625b-353816 | col_h9_r2__t1 | 5_2_route | 11.3 | drt_violations best 111 last 126 rows 27 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv06a1adf6-2806537 | col_h9_r2__t1 | pregrt_ff_hold | 5.6 | repair_TNS best 54758.7 last 54758.7 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv1aac64f0-346266 | col_h9_r2__t1 | pregrt_ff_hold | 4.5 | repair_TNS best 33848 last 33848 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pv9e92407b-2881582 | col_h9_r2__t1 | pregrt_ff_hold | 2.5 | repair_TNS best 162002 last 162002 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pva119e808-1531146 | col_h9_r2__t1 | 5_2_route | 8.5 | last meaningful line 0.1 h ago (1275/1276 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-col_h9_r2__t1__clce45cab5__pvb6ec679e-3828628 | col_h9_r2__t1 | 5_2_route | 11.9 | drt_violations best 155 last 155 rows 17 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc9 | dpkit-kv3_hg_v1p2-202633 | kv3_hg_v1p2 | pregrt_ff_hold | 4.6 | repair_Violations best 3271 last 3279 rows 67 | YOUNG: stage 0.6 h < 1 h |  |
| epyc9 | dpkit-kv3_pv-3360404 | kv3_pv | postcts_gate_TT | 12.1 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-353695 | kv3_pv_v4e | 4_1_cts | 4.5 | last meaningful line 0.3 h ago (7989/7989 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v5ne-2151999 | kv3_pv_v5ne | 4_1_cts | 3.1 | last meaningful line 0.2 h ago (9652/9652 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t74-3780156 | ot_s81sl_leaf__t74 | 5_1_grt | 9.4 | last meaningful line 0.0 h ago (1908/1908 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | fc_s81_leaf__t55_ff_1272367 | fc_s81_leaf__t55_ff_1272367 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | fc_s81_leaf__t55_tt_1272367 | fc_s81_leaf__t55_tt_1272367 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | fundclk-kvc-kv3_pv_v6n-1274472 | fundclk-kvc-kv3_pv_v6n | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-280436-1277 | 280436 | merged_0 | 0.8 | last meaningful line 0.0 h ago (500/500 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | so_4046133_pg_95234b7118 | so_4046133_pg_95234b7118 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | zw_ot_s81sl_leaf__t53__clb66fa5cb | zw_ot_s81sl_leaf__t53 | - | 0.1 |  | NO-DATA: no log found |  |
| intel1 | dpkit-col_h9_r0_p1__t1__pva2e3974f-1793217 | col_h9_r0_p1__t1 | 5_1_grt | 13.8 | last meaningful line 0.3 h ago (1178/1178 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3334040 | col_h9_r0_p2__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 79464 last 79464 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-3208216 | col_h9_r0_p2__t1 | pregrt_ff_hold | 8.2 | repair_TNS best 251721 last 251721 rows 1 | YOUNG: stage 0.4 h < 1 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-3253918 | col_h9_r0_p2__t1 | pregrt_ff_hold | 8.2 | repair_TNS best 122633 last 122633 rows 1 | YOUNG: evidence 2.0 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-2219152 | col_h9_r0_p2__t1 | 5_1_grt | 12.8 | last meaningful line 0.1 h ago (1174/1174 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84-1552975 | col_h9_r0_p2__t1 | 5_1_grt | 13.9 | last meaningful line 0.8 h ago (1288/2296 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-3248548 | col_h9_r0_p5__t1 | pregrt_ff_hold | 8.2 | repair_TNS best 66945.3 last 66945.3 rows 1 | YOUNG: evidence 1.6 h < 2.5 h |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2798058 | col_h9_r1__t1 | pregrt_ff_hold | 11.1 | repair_TNS best 179482 last 179482 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-3137415 | col_h9_r1__t1 | pregrt_ff_hold | 10.9 | repair_TNS best 179482 last 179482 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-col_h9_r2__t1__cl774acf45__pv11b6518d-3169002 | col_h9_r2__t1 | 5_1_grt | 8.2 | last meaningful line 0.1 h ago (3418/3449 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv4937edd4-2515459 | col_h9_r2__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 108008 last 108008 rows 1 | NO-DATA: repair pass in flight: one repair_TNS row, not a measurement of progress |  |
| intel1 | dpkit-dsdv_slice_lepe_nh_mus_LP__t1-2574797 | dsdv_slice_lepe_nh_mus_LP__t1 | 5_2_route | 11.3 | last meaningful line 0.2 h ago (285/286 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel1 | dpkit-dsdv_slice_lepw_mu_LP__t2-2975737 | dsdv_slice_lepw_mu_LP__t2 | 5_1_grt | 11.0 | last meaningful line 0.0 h ago (2805/2816 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v2ne-2164437 | kv3_pv_v2ne | 5_1_grt | 11.3 | last meaningful line 0.3 h ago (280/1284 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel1 | dpkit-kv3_pv_v3e-1626211 | kv3_pv_v3e | pregrt_ff_hold | 13.9 | repair_TNS best 3710.03 last 3710.03 rows 1 | YOUNG: stage 0.8 h < 1 h |  |
| intel1 | dpkit-sle_fw_v2__cl69f5e854-1932528 | sle_fw_v2 | 5_1_grt | 13.8 | last meaningful line 0.3 h ago (1994/2011 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel1 | dpkit-sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv6e886d59-25234 | sle_hc0 | 4_1_cts | 1.8 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel1 | dpkit-sle_hc2__cl9c4c4509__cl3edce1b8-3910765 | sle_hc2 | hat_gate_after_FF | 12.6 | last meaningful line 0.1 h ago (43/43 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel1 | dpkit-sle_sc_v1__cl115da35f-2082724 | sle_sc_v1 | 5_2_route | 13.7 | last meaningful line 0.2 h ago (143/143 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel1 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-4189741 | slw_hc3 | 5_2_route | 12.5 | last meaningful line 0.1 h ago (281/281 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel1 | dpkit-slw_su_l1__cla2a78701-2725917 | slw_su_l1 | 5_2_route | 11.2 | drt_violations best 129926 last 129926 rows 1 | YOUNG: evidence 5.6 h < 7.5 h |  |
| intel1 | drdfull_full5_kv_c0d7_drt | drdfull_full5_kv_c0d7_drt | - | 70.0 |  | NO-DATA: no log found |  |
| intel1 | eco2-base-656250 | eco2-base | - | 5.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3688329 | col_h9_r0_p5__t1 | 5_1_grt | 10.8 | last meaningful line 1.2 h ago (1287/2310 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3692074 | col_h9_r1__t1 | 5_1_grt | 10.8 | last meaningful line 0.7 h ago (1280/2303 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-1608501 | col_h10_r1__t1 | 5_2_route | 17.2 |  | KEEP: col_h10_r1__t1__cl95b37463__pv799da6f8	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h9_r2__t1__cl774acf45__pvea45273b-2185977 | col_h9_r2__t1 | 5_2_route | 10.8 |  | KEEP: col_h9_r2__t1__cl774acf45__pvea45273b	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-2188001 | col_h9_r2__t1 | 5_2_route | 10.8 |  | KEEP: col_h9_r2__t1__clce45cab5__pv2f87774f	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-327959 | col_h9_r1__t1 | 5_2_route | 48.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc2 | dpkit-slw_su_l1__clcc9d0155-1779502 | slw_su_l1 | 5_2_route | 15.6 |  | KEEP: qwen_compute_qc_r002m_1201_ttclk/items/slw_su_l1__clcc9d0155/attempt_5/	QC-FIX	F |  |
| epyc7 | dpkit-hd_lep0N_w-2189694 | hd_lep0N_w | 5_1_grt | 3.4 |  | EXCLUDED: plan priority job (bind/LATCHECK/G0/die-proto) |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3425163 | col_h9_r1__t1 | tt_setup_repair_grt | 13.1 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc8 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-3260906 | col_h9_r1__t1 | 5_2_route | 19.1 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-1991112 | col_h10_r2__t1 | 5_2_route | 17.6 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-3039780 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 3.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvbca8d846-48442 | col_h9_r0_p5__t1 | pregrt_ff_hold | 9.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3903305 | col_h9_r1__t1 | 5_1_grt | 9.4 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-3781662 | col_h9_r1__t1 | pregrt_ff_hold | 9.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pv387d6579-3421190 | col_h9_r1__t1 | pregrt_ff_hold | 6.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc10 | dpkit-sle_su_l1__cl5ea486db-2244217 | sle_su_l1 | 5_2_route | 10.8 | drt_violations best 2256 last 2256 rows 16 | before-window best 98913, window best 2256 | PROGRESS: drt_violations improved 97.7 % in window |  |
| epyc2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv0c1de895-3697808 | col_h10_r2__t1 | pregrt_ff_hold | 5.3 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2047042 | col_h9_r1__t1 | 5_2_route | 15.5 | drt_violations best 17849 last 17849 rows 4 | before-window best 186573, window best 17849 | PROGRESS: drt_violations improved 90.4 % in window |  |
| epyc7 | dpkit-serdes__t3-493619 | serdes__t3 | 4_1_cts | 4.7 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-col_h9_r2__t1__clb8d86cd5__pvf1445dce-1035477 | col_h9_r2__t1 | pregrt_ff_hold | 4.8 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pv09b9967e-881370 | col_h9_r2__t1 | 5_2_route | 17.0 | drt_violations best 232 last 232 rows 32 | before-window best 108141, window best 232 | PROGRESS: drt_violations improved 99.8 % in window |  |
| epyc8 | dpkit-col_h9_r2__t1__clce45cab5__pvcd1d9f5f-2779908 | col_h9_r2__t1 | 5_2_route | 13.3 | drt_violations best 14194 last 14194 rows 3 | before-window best 105920, window best 14194 | PROGRESS: drt_violations improved 86.6 % in window |  |
| epyc8 | dpkit-slw_hc2__cla3497502__cl16607c7a-1879754 | slw_hc2 | pregrt_ff_hold | 13.7 | repair_Violations best 764797 last 764797 rows 14 | before-window best 847557, window best 764797 | PROGRESS: repair_Violations improved 9.8 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv1c15776f-30382 | col_h9_r1__t1 | 5_2_route | 18.8 | drt_violations best 1038 last 1482 rows 19 | before-window best 1146, window best 1038 | PROGRESS: drt_violations improved 9.4 % in window |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-3860431 | col_h9_r1__t1 | pregrt_ff_hold | 5.0 | last meaningful line 0.0 h ago (109/109 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-kv3_hub_Ei-3063846 | kv3_hub_Ei | 5_2_route | 24.9 | drt_violations best 1 last 1 rows 6 | before-window best 63412, window best 1 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-3275341 | ot_s81sl_leaf__t11 | 5_2_route | 32.6 | drt_violations best 5849 last 5849 rows 25 | before-window best 6520, window best 5849 | PROGRESS: drt_violations improved 10.3 % in window |  |
| epyc9 | dpkit-slw_st_a_v1__clfc5867a6__pvdf8e5ca4-930420 | slw_st_a_v1 | 5_2_route | 13.5 | drt_violations best 1588 last 1588 rows 13 | before-window best 109865, window best 1588 | PROGRESS: drt_violations improved 98.6 % in window |  |
| intel1 | dpkit-col_h10_r2__t1__cl99efd374__pv1619ecc6-1604421 | col_h10_r2__t1 | 5_2_route | 16.1 | drt_violations best 16248 last 16248 rows 3 | before-window best 100446, window best 16248 | PROGRESS: drt_violations improved 83.8 % in window |  |
| intel1 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2738642 | col_h9_r0_p3__t1 | pregrt_ff_hold | 11.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-3323566 | col_h9_r0_p4__t1 | pregrt_ff_hold | 8.1 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r0_p5__t1__pvc93af856-3284237 | col_h9_r0_p5__t1 | pregrt_ff_hold | 8.2 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel1 | dpkit-col_h9_r2__t1__clce45cab5__pv40e9fb5a-2511604 | col_h9_r2__t1 | pregrt_ff_hold | 5.5 | repair_TNS best 0 last 0 rows 1 | PROGRESS: repair_TNS last 0 (TNS >= 0: converged/done, not stalled; never cancelled) |  |
| intel2 | dpkit-kv3_pv_v7-1642431 | kv3_pv_v7 | 5_2_route | 44.9 | drt_violations best 157705 last 157705 rows 7 | before-window best 169032, window best 157705 | PROGRESS: drt_violations improved 6.7 % in window |  |
