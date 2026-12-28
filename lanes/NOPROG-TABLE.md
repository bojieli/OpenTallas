# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-27 20:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 147, 'NO-DATA': 21, 'KEEP': 4, 'PROGRESS': 8}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-445879 | dsdv_slice_c1x_C__t7 | 5_2_route | 18.3 | drt_violations best 750 last 2047 rows 21 | before-window best 750, window best 2047 | NO-PROGRESS: drt_violations best 2047 vs 750 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (C1X-B decides; never au |
| epyc13 | otc-235702-17672 | 235702 | drc | 38.2 | last meaningful line 22.6 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 22.6 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| intel2 | dpkit-dsdv_slice_c1x_C__t10-2574077 | dsdv_slice_c1x_C__t10 | 5_2_route | 23.8 | drt_violations best 989 last 3958 rows 18 | before-window best 1042, window best 989 | R5 iteration 15 report: 1002 of 1 | DRT-BOX-STALL: iteration 15 report: 1002 of 1020 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 16.4 | drt_violations best 4147 last 4147 rows 13 | before-window best 5881, window best 4147 | R5 iteration 10 report: 2982 of | DRT-BOX-STALL: iteration 10 report: 2982 of 4706 markers inside one 100 um box at x700 y650 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc10 | dpkit-dsdv_slice_c1x_C__t3-2796475 | dsdv_slice_c1x_C__t3 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.7779 last 0.7779 rows 12 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-dsdv_slice_c1x_C__t7-559098 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 1.7 | overflow best 0.1962 last 0.1962 rows 226 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_mu_C__t1-3953292 | dsdv_slice_lepe_mu_C__t1 | 5_2_route | 2.1 | last meaningful line 0.1 h ago (273/273 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v1-2808164 | kv3_pv_v1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.244 last 0.244 rows 34 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-serdes__t16-904271 | serdes__t16 | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (400/1421 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-2369524 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 0.6 | last meaningful line 0.0 h ago (514/514 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-2771125 | svc_hi_dsdv_svc_rs__t1 | 2_1_floorplan | 0.3 | repair_Viol best 5221 last 5221 rows 37 | YOUNG: stage 0.2 h < 1 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-2860280 | svc_hi_dsdv_svc_rs__t6 | 2_1_floorplan | 0.2 | repair_Viol best 6893 last 6893 rows 111 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t1-3834010 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 2.2 | last meaningful line 0.0 h ago (57327/57327 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | ot-kvdie-strip-v4ne | ot-kvdie-strip-v4ne | 3_1_place_gp_skip_io | 0.1 | overflow best 0.3183 last 0.3183 rows 32 | YOUNG: stage 0.1 h < 1 h |  |
| epyc10 | otc-100407-21496 | 100407 | short | 1.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-1752810-5846 | 1752810 | short | 1.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc10 | otc-1998986-22455 | 1998986 | deck | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-210210-10551 | 210210 | short | 1.9 | last meaningful line 0.1 h ago (46/46 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | otc-2753978-11266 | 2753978 | deck | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-3129092-20286 | 3129092 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc10 | otc-3522401-10502 | 3522401 | short | 2.4 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | otc-594765-12743 | 594765 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | toolfix-softcap | toolfix-softcap | 3_3_place_gp | 0.4 | overflow best 0.3013 last 0.5407 rows 38 | YOUNG: stage 0.2 h < 1 h |  |
| epyc13 | acl-934937 | acl | s2close.queue | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-base_kit-3016985 | base_kit | 3_3_place_gp | 2.1 | last meaningful line 1.8 h ago (352/352 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t12-3721341 | serdes__t12 | tt_setup_repair | 1.6 | repair_Remaining best 305140 last 305140 rows 59 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | dpkit-strip_kit-2884665 | strip_kit | 3_3_place_gp | 2.2 | last meaningful line 1.8 h ago (354/354 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1586006 | svc_hi_dsdv_svc_pvso_entry__t1 | abstract_exact | 22.7 | last meaningful line 1.2 h ago (10/10 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-1456269 | svc_lo_dsdv_svc_rs__t3 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | drcfix-vr-435377f75495 | drcfix-vr-435377f75495 | 435377f75495.vr | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 145.7 |  | NO-DATA: no log found |  |
| epyc13 | otc-1309813-11131 | 1309813 | run | 0.2 | last meaningful line 0.0 h ago (198/198 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-1471152-26402 | 1471152 | deck | 0.1 | last meaningful line 0.1 h ago (169/169 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1518493-25218 | 1518493 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1520446-21286 | 1520446 | full | 0.1 | last meaningful line 0.0 h ago (670/670 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1524067-19301 | 1524067 | route | 0.1 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1558572-7439 | 1558572 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | otc-1564853-1753 | 1564853 | full | 0.1 | last meaningful line 0.0 h ago (646/646 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1566289-329 | 1566289 | full | 0.1 | last meaningful line 0.0 h ago (523/523 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1569886-26831 | 1569886 | full | 0.1 | last meaningful line 0.0 h ago (604/604 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1579202-19958 | 1579202 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-1597958-6350 | 1597958 | deck | 0.0 | last meaningful line 0.0 h ago (37/37 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1607891-2063 | 1607891 | sig_noobs | 0.0 | last meaningful line 0.0 h ago (210/210 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-1617759-24938 | 1617759 | plan3 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-1636651-2104 | 1636651 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-1637972-1436 | 1637972 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc13 | otc-2604563-26823 | 2604563 | short | 2.4 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | otc-288011-14032 | 288011 | short | 1.1 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3041963-16976 | 3041963 | short | 2.1 | last meaningful line 0.3 h ago (28/28 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc13 | otc-3303089-5547 | 3303089 | short | 1.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | otc-3335297-21521 | 3335297 | short | 1.9 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_dsdv_slice_c3x_C__t1-1675100 | s2eco-dp_dsdv_slice_c3x_C__t1 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-kv3_pv_v1n-4056469 | kv3_pv_v1n | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.2 h ago (112/112 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 145.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-397746-0-check | ot-rb-397746-0-check | check | 0.5 | last meaningful line 0.0 h ago (6173/6173 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | ot-rb-573757-2-final.drc | ot-rb-573757-2-final.drc | final.drc | 0.1 | last meaningful line 0.0 h ago (120/120 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-146437-20945 | 146437 | run | 0.7 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-2092558-17211 | 2092558 | deck | 2.8 | last meaningful line 1.0 h ago (358/358 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-2428622-5226 | 2428622 | short | 2.4 | last meaningful line 1.8 h ago (19/19 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-2429584-13061 | 2429584 | short | 2.4 | last meaningful line 1.8 h ago (19/19 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-2441273-7075 | 2441273 | short | 2.4 | last meaningful line 1.8 h ago (19/19 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-2991375-18650 | 2991375 | run | 1.9 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3165931-27253 | 3165931 | merged_8 | 1.7 | last meaningful line 0.0 h ago (212/212 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-3624686-18637 | 3624686 | run | 1.3 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-376968-17934 | 376968 | deck | 4.7 | last meaningful line 1.8 h ago (670/670 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | otc-4098284-37 | 4098284 | run | 0.9 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-414378-8591 | 414378 | deck | 4.7 | last meaningful line 1.8 h ago (670/670 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc14 | otc-661024-25205 | 661024 | gds | 0.3 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-876836-4030 | 876836 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-877515-21586 | 877515 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-885255-265 | 885255 | obs | 0.1 | last meaningful line 0.0 h ago (581/581 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-907828-18143 | 907828 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-958239-3434 | 958239 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | sfcol3-m1v1-pva2370bfd | sfcol3-m1v1-pva2370bfd | - | 2.2 |  | NO-DATA: no log found |  |
| epyc14 | so_3378939_ff_59745 | so_3378939_ff_59745 | sta | 1.5 | last meaningful line 0.2 h ago (109646/109646 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | so_3378939_tt_59745 | so_3378939_tt_59745 | sta | 1.5 | last meaningful line 0.2 h ago (109748/109748 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | so_3893720_ff_71522 | so_3893720_ff_71522 | sta | 1.1 | last meaningful line 0.2 h ago (3548/3548 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | so_3893720_tt_71522 | so_3893720_tt_71522 | sta | 1.1 | last meaningful line 0.2 h ago (4028/4028 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t10-1776641 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 2.0 | overflow best 0.177 last 0.1991 rows 313 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1767447 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 2.0 | overflow best 0.2417 last 0.279 rows 274 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t8-1807411 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 2.0 | overflow best 0.262 last 0.321 rows 271 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-675289 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 2.6 | last meaningful line 0.3 h ago (283/283 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | ot-rb-1031265-0-check | ot-rb-1031265-0-check | check | 0.1 | last meaningful line 0.0 h ago (113/113 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-1053449-0-check | ot-rb-1053449-0-check | check | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | ot-rb-972432-0-check | ot-rb-972432-0-check | check | 0.2 | last meaningful line 0.0 h ago (247/247 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-1009786-29141 | 1009786 | short | 2.4 | last meaningful line 1.8 h ago (19/19 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-1050307-4508 | 1050307 | short | 2.4 | last meaningful line 1.8 h ago (19/19 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | otc-1111289-8324 | 1111289 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1111467-13941 | 1111467 | deck | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1123458-5403 | 1123458 | deck | 0.1 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1123648-28124 | 1123648 | deck | 0.1 | last meaningful line 0.0 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1129142-9739 | 1129142 | deck | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1131911-8599 | 1131911 | deck | 0.1 | last meaningful line 0.0 h ago (22/22 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1162874-21877 | 1162874 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1180335-8196 | 1180335 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-1187502-23650 | 1187502 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2181873-18286 | 2181873 | run | 1.9 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2233183-29312 | 2233183 | run | 1.8 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-2942998-11845 | 2942998 | deck | 1.5 | last meaningful line 0.2 h ago (10/10 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-2971661-31834 | 2971661 | deck | 1.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-3818921-18338 | 3818921 | run | 1.0 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | otc-4097967-25229 | 4097967 | run | 0.8 | last meaningful line 0.0 h ago (1040/1040 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc7 | otc-645799-7909 | 645799 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc7 | otc-877664-20712 | 877664 | deck | 0.2 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-906085-2578 | 906085 | deck | 2.4 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | qrbA-q01rrm1-915921 | qrbA-q01rrm1 | m1v1 | 2.4 | last meaningful line 2.3 h ago (2/2 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | so_3050275_ff_99438 | so_3050275_ff_99438 | sta | 1.4 | last meaningful line 0.2 h ago (6296/6296 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | so_3050275_tt_99438 | so_3050275_tt_99438 | sta | 1.4 | last meaningful line 0.2 h ago (6699/6699 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | so_3112597_short_7649176604 | so_3112597_short_7649176604 | scan | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | so_3260174_ff_56616 | so_3260174_ff_56616 | sta | 1.3 | last meaningful line 0.2 h ago (5926/5926 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | so_3260174_tt_56616 | so_3260174_tt_56616 | sta | 1.3 | last meaningful line 0.1 h ago (6001/6001 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | so_3480882_ff_81577 | so_3480882_ff_81577 | sta | 1.1 | last meaningful line 0.7 h ago (2937/2937 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc7 | so_3480882_tt_81577 | so_3480882_tt_81577 | sta | 1.1 | last meaningful line 0.7 h ago (2940/2940 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepe_mu_C__t1-1719617 | dsdv_slice_lepe_mu_C__t1 | 3_4_place_resized | 2.3 | repair_Remaining best 266916 last 266916 rows 399 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mu_C__t1-1718896 | dsdv_slice_lepw_mu_C__t1 | 3_1_place_gp_skip_io | 2.3 | overflow best 0.9965 last 0.9965 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t4-2674897 | svc_lo_dsdv_svc_rs__t4 | 2_4_floorplan_pdn | 1.7 | last meaningful line 0.8 h ago (657/657 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1626184 | svc_lo_dsdv_svc_rs_w__t1 | 3_3_place_gp | 2.3 | last meaningful line 0.3 h ago (179/179 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-1723685 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 2.3 | last meaningful line 0.2 h ago (51596/51596 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2849349 | svc_lo_dsdv_svc_rs_w__t1 | 2_4_floorplan_pdn | 1.6 | last meaningful line 0.2 h ago (604/604 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1498184-11131 | 1498184 | route | 0.5 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | otc-1500983-30804 | 1500983 | short | 2.4 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-1595865-24792 | 1595865 | short | 2.4 | last meaningful line 0.1 h ago (34/34 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-1650156-27814 | 1650156 | short | 0.3 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1879909-26198 | 1879909 | short | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1881713-21310 | 1881713 | gds | 0.1 | last meaningful line 0.1 h ago (12/12 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1890792-8939 | 1890792 | short | 0.1 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1918799-4943 | 1918799 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc8 | otc-1950386-6530 | 1950386 | route | 0.1 | last meaningful line 0.0 h ago (105/105 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1959050-15422 | 1959050 | gds | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1970479-29895 | 1970479 | route | 0.0 | last meaningful line 0.0 h ago (369/369 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2005977-30815 | 2005977 | plan1 | 0.0 |  | NO-DATA: empty log |  |
| epyc8 | otc-2009478-5634 | 2009478 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2505165-14634 | 2505165 | short | 1.8 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-934511-28411 | 934511 | short | 0.9 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-A-2243155 | rdc1x-pnr-A | pnr_D | 2.0 | last meaningful line 0.0 h ago (1840/1840 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | rdc1x-pnr-D-2282757 | rdc1x-pnr-D | pnr_D | 2.0 | last meaningful line 0.0 h ago (1840/1840 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | so_1192765_ff_25806 | so_1192765_ff_25806 | s2close.queue | 2.7 | last meaningful line 2.6 h ago (2/2 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | so_1192765_tt_25806 | so_1192765_tt_25806 | s2close.queue | 2.7 | last meaningful line 2.6 h ago (2/2 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | S81-SLICE-rstbench-iq-2446605 | S81-SLICE-rstbench-iq | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (32835/32835 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | postcts_gate_TT | 1.2 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 47.5 |  | NO-DATA: no log found |  |
| epyc9 | kvhh-m1v1-c8e | kvhh-m1v1-c8e | prun | 15.1 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | kvhh-m1v1-p | kvhh-m1v1-p | prun | 2.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc9 | otc-2920590-25535 | 2920590 | deck | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_iq_C__t1-2452560 | s2eco-dp_dsdv_slice_iq_C__t1 | - | 5.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_kv512_C__t1-2793361 | s2eco-dp_dsdv_slice_kv512_C__t1 | - | 4.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_C__t1-4027133 | s2eco-dp_dsdv_slice_lepe_mu_C__t1 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | so_2962755_short_0763320ec4 | so_2962755_short_0763320ec4 | signoff_20261228_041224_2825150 | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_kv512_C__t1-641686 | dsdv_slice_kv512_C__t1 | 5_2_route | 4.1 | last meaningful line 0.8 h ago (590/591 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| intel2 | ot-rb-1787618-0-check | ot-rb-1787618-0-check | check | 0.7 | last meaningful line 0.1 h ago (3094/3094 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | ot-rb-2222303-0-check | ot-rb-2222303-0-check | check | 0.4 | last meaningful line 0.1 h ago (8086/8086 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | ot-rb-2603597-0-check | ot-rb-2603597-0-check | check | 0.2 | last meaningful line 0.0 h ago (8077/8077 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | ot-rb-2634616-0-check | ot-rb-2634616-0-check | check | 0.2 | last meaningful line 0.0 h ago (8077/8077 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | otc-560340-6523 | 560340 | deck | 1.4 | last meaningful line 0.2 h ago (55/55 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | so_242418_short_02fa937a0b | so_242418_short_02fa937a0b | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2493263_ff_10838 | so_2493263_ff_10838 | sta | 0.2 | last meaningful line 0.0 h ago (54/54 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | so_2493263_tt_10838 | so_2493263_tt_10838 | sta | 0.1 | last meaningful line 0.1 h ago (36/36 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_612868_short_3a6988874c | so_612868_short_3a6988874c | scan | 0.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel2 | so_645599_short_566976b273 | so_645599_short_566976b273 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-dsdv_slice_c1x_C__t5-1457007 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.5 | overflow best 0.3806 last 0.8576 rows 192 | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla2127225-2353112 | serdes__t15 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2431455 | serdes__t15 | 5_1_grt | 1.5 | last meaningful line 0.0 h ago (274/274 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t6-1569479 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 2.3 | last meaningful line 0.1 h ago (211/211 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 145.7 |  | NO-DATA: no log found |  |
| intel3 | otc-2066720-1920 | 2066720 | short | 1.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-2068075-7411 | 2068075 | short | 1.9 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-2099289-6440 | 2099289 | short | 1.8 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3151565-16813 | 3151565 | short | 0.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3160633-9139 | 3160633 | deck | 0.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3161260-1881 | 3161260 | short | 0.7 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | otc-3503236-24946 | 3503236 | deck | 0.3 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | otc-3643892-26534 | 3643892 | route | 0.2 | last meaningful line 0.0 h ago (434/434 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_col_h9_r0_p5__t1__pvee6f8140-1130762-ins | s2eco-dp_col_h9_r0_p5__t1 | drv | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-dp_col_h9_r2__t1__clce45cab5__pvfb42a1ad-2921871 | s2eco-dp_col_h9_r2__t1 | route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | s81col-c3-pv0713a75a-1029543-4 | s81col-c3-pv0713a75a-1029543 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | s81col-c3-pv8995e794-1885270-1 | s81col-c3-pv8995e794-1885270 | route | 1.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t9-2649241 | dsdv_slice_c1x_C__t9 | 5_2_route | 16.3 | drt_violations best 471 last 2796 rows 26 | before-window best 977, window best 471 | PROGRESS: drt_violations improved 51.8 % in window |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-2555976 | svc_lo_dsdv_svc_rs__t7 | 4_1_cts | 24.6 | last meaningful line 4.8 h ago (58026/58026 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-4037688-19981 | 4037688 | run | 0.8 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| epyc9 | dpkit-serdes__t1__clfe1f0815-1554127 | serdes__t1 | 4_2_tapbal_grt | 1.6 | repair_Violations best 0 last 0 rows 2 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3890002 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_2_route | 14.4 | drt_violations best 332331 last 332331 rows 1 | before-window best 332331, window best 332331 | PROGRESS: drt_violations: active iteration at 152913 < best completed total 332331 (in-ite |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t5-1534320 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 2.4 | grt_overflow best 0 last 14 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t6-2300980 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 21.4 | repair_Violations best 0 last 0 rows 14 | PROGRESS: repair_Violations reached 0 |  |
| intel3 | dpkit-svc_lo_dsdv_svc_rs__t2-1701106 | svc_lo_dsdv_svc_rs__t2 | 4_1_cts | 13.1 | last meaningful line 6.5 h ago (66695/66695 lines) | PROGRESS: computing (2.29 cores), quiet 6.51 h < 12 h: silence is not a stall while the CP |  |
