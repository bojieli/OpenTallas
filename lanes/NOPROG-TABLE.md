# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 00:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 95, 'NO-DATA': 19, 'KEEP': 1, 'PROGRESS': 10}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 66.2 | last meaningful line 26.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 13.9 | drt_violations best 1198 last 1198 rows 16 | before-window best 1719, window best 1198 | R5 iteration 15 report: 1198 of | DRT-BOX-STALL: iteration 15 report: 1198 of 1198 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 29.2 | drt_violations best 2349 last 5214 rows 19 | before-window best 3386, window best 2349 | R5 iteration 15 report: 2445 of | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 44.4 | drt_violations best 3912 last 7214 rows 20 | before-window best 3912, window best 7214 | NO-PROGRESS: drt_violations best 7214 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | acl-2740141 | acl | s2close.queue | 1.5 | last meaningful line 1.5 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | brave_euler | brave_euler | m8w | 2.1 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | cool_mclaren | cool_mclaren | m8w | 2.1 | last meaningful line 2.0 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1429266 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 2.3 | overflow best 0.3511 last 0.4829 rows 168 | YOUNG: stage 0.6 h < 1 h |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc10 | jovial_antonelli | jovial_antonelli | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | ot-rb-595711-0-check | ot-rb-595711-0-check | check | 0.0 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | ot-rb-619825-0-check | ot-rb-619825-0-check | check | 0.0 | last meaningful line 0.0 h ago (240098/240098 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-186897-10247 | 186897 | deck | 0.4 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | otc-613419-13904 | 613419 | gds | 0.0 | last meaningful line 0.0 h ago (2/2 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 2.1 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | vibrant_archimedes | vibrant_archimedes | m8w | 2.1 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc10 | vibrant_fermat | vibrant_fermat | m8w | 1.9 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 5.0 | last meaningful line 4.8 h ago (9/9 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-771310 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.4 | overflow best 0.4406 last 0.9935 rows 152 | YOUNG: stage 0.8 h < 1 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-3011682 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (54166/54166 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | interesting_heisenberg | interesting_heisenberg | chk_new | 0.2 | last meaningful line 0.0 h ago (96/96 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 173.7 |  | NO-DATA: no log found |  |
| epyc13 | nifty_napier | nifty_napier | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | optimistic_agnesi | optimistic_agnesi | chk_in | 0.1 | last meaningful line 0.0 h ago (199/199 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | ot-rb-843141-0-check | ot-rb-843141-0-check | check | 0.0 | last meaningful line 0.0 h ago (107/107 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 14.4 | last meaningful line 4.7 h ago (958/958 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc13 | otc-555678-26724 | 555678 | deck | 0.3 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | otc-664879-25312 | 664879 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | so_3893416_ff_21017 | so_3893416_ff_21017 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (11/11 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | so_3893416_tt_21017 | so_3893416_tt_21017 | s2close.queue | 0.9 | last meaningful line 0.8 h ago (11/11 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | vigorous_herschel | vigorous_herschel | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2768213 | kv3_pv_v1n | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (435/435 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-2970037 | kv3_pv_v1n | 5_1_grt | 0.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t7-1011446 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 2.6 | last meaningful line 1.3 h ago (2239/2239 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 172.8 |  | NO-DATA: no log found |  |
| epyc14 | ot-canary-3076325 | ot-canary | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | ot-rb-2540176-0-check | ot-rb-2540176-0-check | check | 0.6 | last meaningful line 0.1 h ago (11802/11802 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-1309359-23103 | 1309359 | short_in | 2.3 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1802795-3982 | 1802795 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-1805274-7762 | 1805274 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-1806062-145 | 1806062 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-1806733-28299 | 1806733 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-1806847-7133 | 1806847 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc14 | otc-1830867-29553 | 1830867 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | otc-1982147-12462 | 1982147 | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc14 | otc-2851064-17858 | 2851064 | deck | 0.2 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | angry_liskov | angry_liskov | m8w | 5.3 | last meaningful line 5.0 h ago (9/9 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 3.1 | last meaningful line 0.0 h ago (145/145 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3102838 | kv3_pv_v1n | 5_1_grt | 2.8 | last meaningful line 0.3 h ago (579/1586 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | ir_in | 2.5 | last meaningful line 1.2 h ago (885/885 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | goofy_greider | goofy_greider | - | 4.8 |  | NO-DATA: no log found |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 2.8 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-3528525-2-check_digest | ot-rb-3528525-2-check_digest | check_digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | otc-2190410-10382 | 2190410 | m8w | 3.3 | last meaningful line 3.3 h ago (9/9 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc7 | otc-2529109-746 | 2529109 | rr | 0.4 | last meaningful line 0.0 h ago (308/308 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2850165-17558 | 2850165 | base.cdrc | 0.2 | last meaningful line 0.2 h ago (111/111 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | otc-3021324-5953 | 3021324 | deck_pin | 2.8 | last meaningful line 2.7 h ago (1/1 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-3139992-5404 | 3139992 | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco3 | 2.8 | last meaningful line 0.3 h ago (256/256 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-3480848-28215 | 3480848 | shorts | 2.5 |  | NO-DATA: empty log |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 1.9 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 1.9 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 1.6 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc7 | stupefied_tharp | stupefied_tharp | pg_in | 0.4 | last meaningful line 0.2 h ago (7/7 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | admiring_mirzakhani | admiring_mirzakhani | m8w | 2.8 | last meaningful line 2.8 h ago (9/9 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc8 | adoring_gauss | adoring_gauss | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | bold_mahavira | bold_mahavira | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | clever_kepler | clever_kepler | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | determined_vaughan | determined_vaughan | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | kit_views | 5.1 |  | NO-DATA: empty log |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | tt_setup_repair_grt | 8.9 | last meaningful line 0.0 h ago (38/38 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | eager_napier | eager_napier | m8w | 0.7 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | hardcore_germain | hardcore_germain | m8w | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | magical_turing | magical_turing | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | modest_meitner | modest_meitner | m8w | 1.2 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | nice_colden | nice_colden | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | ot-rb-884762-0-digest | ot-rb-884762-0-digest | digest | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1021032-28742 | 1021032 | chk_in | 0.1 | last meaningful line 0.0 h ago (206/206 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1083376-30642 | 1083376 | rr | 0.1 | last meaningful line 0.0 h ago (128/128 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1096674-14700 | 1096674 | rr | 0.1 | last meaningful line 0.0 h ago (228/228 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1104641-25972 | 1104641 | check | 0.1 | last meaningful line 0.1 h ago (166/166 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-1179764-7081 | 1179764 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-1181854-21415 | 1181854 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-3431750-31158 | 3431750 | deck | 1.7 | last meaningful line 0.3 h ago (75/75 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc8 | otc-790002-28278 | 790002 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | otc-822708-7050 | 822708 | rr | 0.3 | last meaningful line 0.0 h ago (303/303 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-867938-26413 | 867938 | gds | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | peaceful_sanderson | peaceful_sanderson | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | quirky_meitner | quirky_meitner | m8w | 0.8 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | silly_jang | silly_jang | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | sleepy_driscoll | sleepy_driscoll | m8w | 1.1 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | so_1044507_tt_47004 | so_1044507_tt_47004 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_869581_ff_13616 | so_869581_ff_13616 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_869581_tt_13616 | so_869581_tt_13616 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | suspicious_beaver | suspicious_beaver | m8w | 5.1 | last meaningful line 5.0 h ago (9/9 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc8 | zen_lamarr | zen_lamarr | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-3304919 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 0.6 | overflow best 0.4661 last 0.4661 rows 36 | YOUNG: stage 0.4 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-2107382 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 2.0 | last meaningful line 0.1 h ago (3755/3761 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | pregrt_ff_hold | 13.1 | repair_TNS best 8254.08 last 8254.08 rows 33 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | pregrt_ff_hold | 13.0 | repair_TNS best 9748.72 last 9748.72 rows 3 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 75.5 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3072480-0-check | ot-rb-3072480-0-check | check | 0.9 | last meaningful line 0.2 h ago (328/328 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | ot-rb-3663436-0-check | ot-rb-3663436-0-check | check | 0.2 | last meaningful line 0.0 h ago (11300/11300 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-2599809-23951 | 2599809 | deck | 1.5 | last meaningful line 0.3 h ago (37/37 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | otc-2920122-13289 | 2920122 | deck | 1.1 | last meaningful line 0.2 h ago (28/28 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | otc-3219972-22887 | 3219972 | short | 0.7 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 5.6 | last meaningful line 5.5 h ago (5/5 lines) | YOUNG: evidence 5.6 h < 7.5 h |  |
| epyc9 | otc-3680063-13713 | 3680063 | short | 0.2 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_3738549_ff_97652 | so_3738549_ff_97652 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | so_3738549_tt_97652 | so_3738549_tt_97652 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 16.0 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | abstract_exact | 20.1 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 0.7 | last meaningful line 0.1 h ago (2536/2536 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 173.7 |  | NO-DATA: no log found |  |
| intel3 | otc-1007690-28292 | 1007690 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-2348995 | s2eco-dp_col_h10_r0_p1__t1 | route | 3.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 24.6 | drt_violations best 457 last 1463 rows 34 | before-window best 496, window best 457 | PROGRESS: drt_violations improved 7.9 % in window |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 8.0 | last meaningful line 2.0 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 3.1 | repair_TNS best 9.04798e+06 last 9.04798e+06 rows 1216 | before-window best 1.01847e+07, window best 9.04798e+06 | PROGRESS: repair_TNS improved 11.2 % in window |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 9.1 | last meaningful line 1.1 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 7.7 | last meaningful line 1.0 h ago (97/98 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 11.6 | drt_violations best 56 last 56 rows 8 | before-window best 95926, window best 56 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 16.6 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | otc-3617218-3863 | 3617218 | deck | 16.0 | last meaningful line 2.4 h ago (694/694 lines) | PROGRESS: log still growing |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 9.3 | last meaningful line 9.3 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 9.26 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 9.3 | last meaningful line 9.3 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 9.26 h < 12 h: silence is not a stall while the CPU w |  |
