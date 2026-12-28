# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 20:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 156, 'NO-DATA': 26, 'KEEP': 6, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 18.8 | drt_violations best 750 last 2047 rows 21 | before-window best 750, window best 2047 | NO-PROGRESS: drt_violations best 2047 vs 750 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-B decides; never au |
| epyc13 | otc-235702-17672 | 235702 | drc | 38.7 | last meaningful line 22.7 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.7 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 24.3 | drt_violations best 989 last 3958 rows 18 | before-window best 1042, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 16.9 | drt_violations best 4147 last 4147 rows 13 | before-window best 5349, window best 4147 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.8 | overflow best 0.3422 last 0.3422 rows 37 | YOUNG: stage 0.7 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 2.2 | overflow best 0.7812 last 0.7812 rows 24 | YOUNG: stage 0.3 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 2.6 | last meaningful line 0.2 h ago (455/455 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-2808164 | kv3_pv_v1 | 3_3_place_gp | 0.8 | overflow best 0.3 last 0.6021 rows 29 | YOUNG: stage 0.4 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | 5_1_grt | 2.0 | last meaningful line 0.0 h ago (2119/2119 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 1.1 | last meaningful line 0.2 h ago (523/524 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-2771125 | svc_hi_dsdv_svc_rs__t1 | 2_4_floorplan_pdn | 0.8 | last meaningful line 0.0 h ago (306/306 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-2860280 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.7 | last meaningful line 0.0 h ago (1574/1574 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3834010 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 2.7 | last meaningful line 0.3 h ago (57358/57358 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc10 | ot-kvdie-strip-v4ne | ot-kvdie-strip-v4ne | 3_3_place_gp | 0.4 | overflow best 0.4458 last 0.4487 rows 15 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | otc-100407-21496 | 100407 | short | 2.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1998986-22455 | 1998986 | deck | 1.3 | last meaningful line 1.3 h ago (1/1 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | otc-210210-10551 | 210210 | short | 2.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-2753978-11266 | 2753978 | deck | 0.8 | last meaningful line 0.1 h ago (61/61 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-3129092-20286 | 3129092 | deck | 0.6 |  | NO-DATA: empty log |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 2.9 | last meaningful line 0.5 h ago (37/37 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc10 | otc-3668140-26630 | 3668140 | short | 0.2 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-594765-12743 | 594765 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc10 | toolfix-softcap | toolfix-softcap | 3_5_place_dp | 0.9 | last meaningful line 0.0 h ago (134/134 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 1.0 | last meaningful line 1.0 h ago (4/4 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | dpkit-base_kit-3016985 | base_kit | 3_3_place_gp | 2.6 | overflow best 0.3025 last 0.3801 rows 36 | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | 5_1_grt | 2.1 | last meaningful line 0.0 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-strip_kit-2884665 | strip_kit | 3_3_place_gp | 2.7 | overflow best 0.305 last 0.3447 rows 41 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (64/64 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 146.2 |  | NO-DATA: no log found |  |
| epyc13 | ot-rb-2292746-0-check | ot-rb-2292746-0-check | check | 0.0 | last meaningful line 0.0 h ago (205/205 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-2322461-0-check | ot-rb-2322461-0-check | check | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-2323231-0-check | ot-rb-2323231-0-check | check | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-2324789-0-check | ot-rb-2324789-0-check | check | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 0.6 | last meaningful line 0.3 h ago (193/193 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1564853-1753 | 1564853 | full | 0.6 | last meaningful line 0.5 h ago (646/646 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1566289-329 | 1566289 | full | 0.6 | last meaningful line 0.3 h ago (646/646 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1569886-26831 | 1569886 | full | 0.6 | last meaningful line 0.3 h ago (646/646 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc13 | otc-1966479-23078 | 1966479 | short | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-1976266-19245 | 1976266 | short | 0.3 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-2097927-4827 | 2097927 | short | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2118993-5591 | 2118993 | route | 0.2 | last meaningful line 0.0 h ago (399/399 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2249215-14487 | 2249215 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2276816-13443 | 2276816 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-2311420-3712 | 2311420 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 2.9 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 2.6 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc13 | otc-3303089-5547 | 3303089 | short | 2.4 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-4056469 | kv3_pv_v1n | 2_4_floorplan_pdn | 1.4 | last meaningful line 0.5 h ago (112/112 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-975168 | svc_hi_dsdv_svc_pvso_entry__t1 | 2_1_floorplan | 0.5 | repair_Viol best 5226 last 5226 rows 52 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | kqc-l6_t2-1231709 | l6_t2 | 5_2_route | 0.3 | drt_violations best 3620 last 3620 rows 2 | YOUNG: stage 0.3 h < 1 h |  |
| epyc14 | kqc-l6_t2-1231709-lec | l6_t2 | lec | 0.3 | LEC last write 0.0 h ago | YOUNG: evidence 0.3 h < 6 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 145.5 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-1249435-2-final.drc | ot-rb-1249435-2-final.drc | final.drc | 0.0 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-1322190-1-check_digest | ot-rb-1322190-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | ot-rb-1505515-0-check | ot-rb-1505515-0-check | check | 0.1 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | ot-rb-397746-2-check_digest | ot-rb-397746-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1462656-2666 | 1462656 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-146437-20945 | 146437 | short | 1.2 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-1504141-7280 | 1504141 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1537722-18383 | 1537722 | short | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1543963-26582 | 1543963 | witness | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1551250-4130 | 1551250 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1562289-18035 | 1562289 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 3.3 | last meaningful line 1.5 h ago (358/358 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 2.9 | last meaningful line 0.2 h ago (34/34 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 2.9 | last meaningful line 0.2 h ago (34/34 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 2.9 | last meaningful line 0.2 h ago (34/34 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc14 | otc-2991375-18650 | 2991375 | short | 2.4 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | short | 1.8 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-661024-25205 | 661024 | gds | 0.8 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | otc-907828-18143 | 907828 | deck | 0.5 | last meaningful line 0.3 h ago (19/19 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | otc-966697-10108 | 966697 | short | 0.5 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 2.7 |  | NO-DATA: no log found |  |
| epyc14 | so_3378939_short_bfe98de623 | so_3378939_short_bfe98de623 | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | so_3893720_ff_71522 | so_3893720_ff_71522 | sta | 1.6 | last meaningful line 0.2 h ago (132631/132631 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | so_4063072_short_b9f534315a | so_4063072_short_b9f534315a | scan | 0.4 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-1776641 | dsdv_slice_c1x_C__t10 | 3_5_place_dp | 2.5 | last meaningful line 0.0 h ago (61/61 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1767447 | dsdv_slice_c1x_C__t8 | 3_5_place_dp | 2.5 | repair_Violations best 1.03211e+06 last 1.03211e+06 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1807411 | dsdv_slice_c1x_C__t8 | 3_4_place_resized | 2.5 | last meaningful line 0.0 h ago (839/839 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 3.1 | last meaningful line 0.8 h ago (283/283 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | ot-rb-1746550-1-check | ot-rb-1746550-1-check | check | 0.1 | last meaningful line 0.0 h ago (213/213 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1801653-0-check | ot-rb-1801653-0-check | check | 0.1 | last meaningful line 0.0 h ago (222/222 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1814284-0-check | ot-rb-1814284-0-check | check | 0.1 | last meaningful line 0.0 h ago (104/104 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 2.9 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 2.9 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-1123648-28124 | 1123648 | deck | 0.6 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1129142-9739 | 1129142 | deck | 0.6 | last meaningful line 0.5 h ago (10/10 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | otc-1180335-8196 | 1180335 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc7 | otc-1519255-6565 | 1519255 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1671912-31500 | 1671912 | deck | 0.2 | last meaningful line 0.1 h ago (28/28 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1791253-24944 | 1791253 | deck | 0.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1820838-21325 | 1820838 | deck | 0.1 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1829036-12529 | 1829036 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1872804-3513 | 1872804 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1875217-7149 | 1875217 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1875218-22928 | 1875218 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1875219-26040 | 1875219 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1875225-2052 | 1875225 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1914242-25819 | 1914242 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1919045-24367 | 1919045 | deck | 0.0 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1949235-20463 | 1949235 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2181873-18286 | 2181873 | short | 2.4 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-2233183-29312 | 2233183 | short | 2.3 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-2942998-11845 | 2942998 | deck | 2.0 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | otc-2971661-31834 | 2971661 | deck | 2.0 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | short | 1.5 | last meaningful line 0.2 h ago (46/46 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-906085-2578 | 906085 | deck | 2.9 | last meaningful line 0.6 h ago (37/37 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | m1v1 | 2.9 | last meaningful line 2.8 h ago (2/2 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc7 | so_3050275_ff_99438 | so_3050275_ff_99438 | sta | 1.9 | last meaningful line -0.0 h ago (68699/68699 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | so_3050275_tt_99438 | so_3050275_tt_99438 | sta | 1.9 | last meaningful line -0.0 h ago (73276/73276 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 1.8 | last meaningful line 0.1 h ago (5935/5935 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 1.8 | last meaningful line 0.5 h ago (6001/6001 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 1.6 | last meaningful line 1.2 h ago (2937/2937 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 1.6 | last meaningful line 1.2 h ago (2940/2940 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 2.8 | overflow best 0.4892 last 0.4892 rows 33 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.8 | last meaningful line 0.0 h ago (1156/1156 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1723685 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (51611/51611 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 3_1_place_gp_skip_io | 2.1 | overflow best 0.8677 last 0.8677 rows 4 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | ot-rb-2352194-3-check_gaps | ot-rb-2352194-3-check_gaps | check_gaps | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | ot-rb-2425886-0-check | ot-rb-2425886-0-check | check | 0.2 | last meaningful line 0.0 h ago (194304/194304 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | route | 1.0 | last meaningful line 0.1 h ago (373/373 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 2.9 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 2.9 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc8 | otc-1650156-27814 | 1650156 | run | 0.8 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1879909-26198 | 1879909 | run | 0.6 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1918799-4943 | 1918799 | deck | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-2073627-18856 | 2073627 | route | 0.5 | last meaningful line 0.0 h ago (225/225 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-2471133-30770 | 2471133 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2473773-9733 | 2473773 | deck | 0.1 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2477002-24590 | 2477002 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2477496-25820 | 2477496 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2479621-12830 | 2479621 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2505165-14634 | 2505165 | run | 2.3 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2614226-13225 | 2614226 | deck | 0.0 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2614793-8541 | 2614793 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2618804-26679 | 2618804 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2618840-32355 | 2618840 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2619336-21862 | 2619336 | deck | 0.0 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2632282-27204 | 2632282 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2644204-5183 | 2644204 | plan3 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-2644614-21101 | 2644614 | plan3 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-2647635-21501 | 2647635 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2649538-16566 | 2649538 | core | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-2650668-23963 | 2650668 | deck | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | ppr-dpkit-svc_lo_dsdv_svc_rs__t5-1339080-2328209 | ppr-dpkit-svc_lo_dsdv_svc_rs__t5-1339080 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | rdc1x-grt-A-2290138 | rdc1x-grt-A | pnr_D | 0.3 | last meaningful line 0.2 h ago (2228/2228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | rdc1x-grt-B-2293259 | rdc1x-grt-B | pnr_D | 0.3 | last meaningful line 0.2 h ago (2228/2228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | rdc1x-grt-C-2292573 | rdc1x-grt-C | pnr_D | 0.3 | last meaningful line 0.2 h ago (2228/2228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | rdc1x-grt-D-2291923 | rdc1x-grt-D | pnr_D | 0.3 | last meaningful line 0.2 h ago (2228/2228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | rdc1x-grt-N-2290965 | rdc1x-grt-N | pnr_D | 0.3 | last meaningful line 0.2 h ago (2228/2228 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 3.2 | last meaningful line 3.1 h ago (2/2 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 3.2 | last meaningful line 3.1 h ago (2/2 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | pregrt_ff_hold | 2.1 | repair_TNS best 1967.63 last 1967.63 rows 14 | YOUNG: evidence 2.1 h < 2.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 1.7 | last meaningful line 0.3 h ago (47/47 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 48.0 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 15.6 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 3.2 | last meaningful line 0.2 h ago (43/43 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-2920590-25535 | 2920590 | deck | 0.6 |  | NO-DATA: empty log |  |
| epyc9 | otc-3048325-30078 | 3048325 | planted | 0.4 | last meaningful line 0.0 h ago (1043/1043 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 5.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 3.7 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 4.6 | last meaningful line 0.7 h ago (592/593 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| intel2 | ot-rb-2222303-0-check | ot-rb-2222303-0-check | check | 0.9 | last meaningful line 0.1 h ago (8094/8094 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | ot-rb-2603597-0-check | ot-rb-2603597-0-check | check | 0.7 | last meaningful line 0.1 h ago (8090/8090 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | ot-rb-2634616-0-check | ot-rb-2634616-0-check | check | 0.7 | last meaningful line 0.1 h ago (8090/8090 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | otc-560340-6523 | 560340 | deck | 1.9 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | so_242418_short_02fa937a0b | so_242418_short_02fa937a0b | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel2 | so_2493263_ff_10838 | so_2493263_ff_10838 | sta | 0.7 | last meaningful line 0.1 h ago (1194/1194 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_2493263_tt_10838 | so_2493263_tt_10838 | sta | 0.6 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.0 | overflow best 0.187 last 0.2107 rows 277 | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 2.0 | repair_Remaining best 88252 last 88252 rows 376 | YOUNG: stage 0.9 h < 1 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 2.0 | last meaningful line 0.2 h ago (402/1417 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-3960650 | svc_hi_dsdv_svc_rs__t5 | 5_2_route | 0.3 | last meaningful line 0.0 h ago (1035/1035 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t5-3836009 | svc_lo_dsdv_svc_rs__t5 | 5_1_grt | 0.4 | last meaningful line 0.1 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 2.8 | last meaningful line 0.1 h ago (230/230 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 146.2 |  | NO-DATA: no log found |  |
| intel3 | ot-rb-4088309-0-check | ot-rb-4088309-0-check | check | 0.1 | last meaningful line 0.0 h ago (116/116 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-2066720-1920 | 2066720 | run | 2.4 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | run | 2.3 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3151565-16813 | 3151565 | run | 1.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | run | 1.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel3 | otc-3913212-20858 | 3913212 | m1v1 | 0.3 | last meaningful line 0.3 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-4139038-30653 | 4139038 | gds | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel3 | otc-4153465-29318 | 4153465 | plan3 | 0.1 |  | NO-DATA: empty log |  |
| epyc13 | s81col-c3-pvc6132d1e-2251756-scan0 | s81col-c3-pvc6132d1e-2251756-scan0 | scan | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1130762 | s2eco-dp_col_h9_r0_p5__t1 | route | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | s81col-c3-pvf1445dce-1917739-scan0 | s81col-c3-pvf1445dce-1917739-scan0 | scan | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvfb42a1ad-2921871 | s2eco-dp_col_h9_r2__t1 | route | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-1 | s81col-c3-pv8995e794-1885270 | route | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 16.8 | drt_violations best 471 last 1104 rows 27 | before-window best 975, window best 471 | PROGRESS: drt_violations improved 51.7 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 25.1 | last meaningful line 5.3 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-4037688-19981 | 4037688 | run | 1.3 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | otc-4097967-25229 | 4097967 | run | 1.3 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1719617 | dsdv_slice_lepe_mu_C__t1 | 3_5_place_dp | 2.8 | repair_Violations best 0 last 0 rows 15 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 1.1 | repair_Violations best 0 last 0 rows 1 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 14.9 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 21.9 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 13.6 | last meaningful line 7.0 h ago (66695/66695 lines) | PROGRESS: computing (2.45 cores), quiet 7.01 h < 12 h: silence is not a stall while the CP |  |
