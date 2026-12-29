# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 00:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 2, 'DRT-BOX-STALL': 2, 'YOUNG': 104, 'NO-DATA': 13, 'KEEP': 1, 'PROGRESS': 9}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 65.9 | last meaningful line 26.8 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 26.8 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 13.6 | drt_violations best 1342 last 1342 rows 15 | before-window best 1820, window best 1342 | R5 iteration 10 report: 1820 of | DRT-BOX-STALL: iteration 10 report: 1820 of 1820 markers inside one 100 um box at x1250 y850 (> | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-sle_ctl__cla4f6f12f-1982486 | sle_ctl | 5_2_route | 28.9 | drt_violations best 2349 last 5214 rows 19 | before-window best 4512, window best 2349 | R5 iteration 15 report: 2445 of | DRT-BOX-STALL: iteration 15 report: 2445 of 2821 markers inside one 100 um box at x200 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| intel3 | dpkit-dsdv_slice_c1x_C__t10-2764956 | dsdv_slice_c1x_C__t10 | 5_2_route | 44.2 | drt_violations best 3912 last 7214 rows 20 | before-window best 3912, window best 7214 | NO-PROGRESS: drt_violations best 7214 vs 3912 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (REVIEW-C1X decides; nev |
| epyc10 | acl-2740141 | acl | s2close.queue | 1.3 | last meaningful line 1.3 h ago (4/4 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | brave_euler | brave_euler | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | cool_mclaren | cool_mclaren | m8w | 1.8 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | cranky_ellis | cranky_ellis | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-1429266 | dsdv_slice_lepe_nh_mus_C__t1 | 3_3_place_gp | 2.1 | last meaningful line 0.3 h ago (90/90 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs_w__t1-2282964 | svc_lo_dsdv_svc_rs_w__t1 | 5_1_grt | 4.7 | last meaningful line 1.5 h ago (1596/2617 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc10 | hardcore_albattani | hardcore_albattani | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | jovial_antonelli | jovial_antonelli | m8w | 1.3 | last meaningful line 1.0 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc10 | ot-rb-3583606-2-check_digest | ot-rb-3583606-2-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-186897-10247 | 186897 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-197244-12023 | 197244 | deck | 0.1 | last meaningful line 0.0 h ago (19/19 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | otc-3813395-24325 | 3813395 | deck | 3.4 | last meaningful line 1.0 h ago (75/75 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc10 | otc-4193257-15905 | 4193257 | deck | 0.3 | last meaningful line 0.0 h ago (75/75 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | practical_nightingale | practical_nightingale | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | trusting_bell | trusting_bell | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | vibrant_archimedes | vibrant_archimedes | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc10 | vibrant_fermat | vibrant_fermat | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc13 | brave_driscoll | brave_driscoll | m8w | 4.7 | last meaningful line 4.5 h ago (9/9 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t5-771310 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 3.1 | last meaningful line 0.3 h ago (86/86 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t3-3011682 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 1.4 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | festive_bhaskara | festive_bhaskara | m8w | 0.8 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc13 | funny_tharp | funny_tharp | chk_plant | 0.1 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 173.4 |  | NO-DATA: no log found |  |
| epyc13 | nifty_napier | nifty_napier | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | ot-rb-374165-1-check_digest | ot-rb-374165-1-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-3306198-10467 | 3306198 | sta_new | 14.2 | last meaningful line 4.5 h ago (958/958 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc13 | otc-555678-26724 | 555678 | deck | 0.0 | last meaningful line 0.0 h ago (10/10 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | otc-563084-5253 | 563084 | plan6 | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | so_3893416_ff_21017 | so_3893416_ff_21017 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | so_3893416_tt_21017 | so_3893416_tt_21017 | s2close.queue | 0.7 | last meaningful line 0.5 h ago (11/11 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | thirsty_einstein | thirsty_einstein | chk_new | 0.1 | last meaningful line 0.0 h ago (91/91 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | vigorous_herschel | vigorous_herschel | m8w | 1.6 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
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
| epyc7 | angry_liskov | angry_liskov | m8w | 5.1 | last meaningful line 4.8 h ago (9/9 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t7-2488509 | dsdv_slice_c1x_C__t7 | 3_1_place_gp_skip_io | 2.9 | overflow best 0.2622 last 0.2622 rows 40 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1n-3102838 | kv3_pv_v1n | 5_1_grt | 2.5 | last meaningful line 0.1 h ago (579/581 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | epic_jennings | epic_jennings | ir_in | 2.3 | last meaningful line 1.0 h ago (885/885 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc7 | goofy_greider | goofy_greider | m8w | 4.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | laughing_bardeen | laughing_bardeen | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | ot-rb-3528525-0-check | ot-rb-3528525-0-check | check | 2.3 | last meaningful line 0.1 h ago (118938/118938 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | otc-1007103-8598 | 1007103 | lec | 1.1 | LEC last write 1.1 h ago | YOUNG: evidence 1.1 h < 6 h |  |
| epyc7 | otc-149847-25649 | 149847 | m8w | 1.8 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | otc-2016939-31614 | 2016939 | deck | 0.4 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-2190410-10382 | 2190410 | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-2217394-6668 | 2217394 | m8w | 3.1 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc7 | otc-2529109-746 | 2529109 | rr | 0.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-3021324-5953 | 3021324 | shorts | 2.6 |  | NO-DATA: empty log |  |
| epyc7 | otc-3139992-5404 | 3139992 | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-3143461-12587 | 3143461 | eco3 | 2.5 | last meaningful line 0.1 h ago (256/256 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | otc-3480848-28215 | 3480848 | merged_7 | 2.3 | last meaningful line 0.0 h ago (218/218 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-379909-9186 | 379909 | m8w | 1.6 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-384438-10195 | 384438 | m8w | 1.6 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | otc-688913-21746 | 688913 | m8w | 1.4 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc7 | stupefied_tharp | stupefied_tharp | pg_in | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | admiring_mirzakhani | admiring_mirzakhani | m8w | 2.6 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | adoring_gauss | adoring_gauss | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | bold_mahavira | bold_mahavira | m8w | 2.5 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | clever_kepler | clever_kepler | m8w | 1.5 | last meaningful line 1.3 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | determined_vaughan | determined_vaughan | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-coll_core-3512445 | coll_core | generate_abstract | 4.9 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pv_v3-646361 | kv3_pv_v3 | synth_odb_v | 0.2 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-serdes__t15__cla2127225-3537368 | serdes__t15 | 5_1_grt | 8.6 | last meaningful line 0.0 h ago (2271/2275 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc8 | eager_napier | eager_napier | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | hardcore_germain | hardcore_germain | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | magical_turing | magical_turing | m8w | 0.5 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | modest_meitner | modest_meitner | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc8 | nice_colden | nice_colden | m8w | 0.4 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | ot-rb-4141284-4-check_digest | ot-rb-4141284-4-check_digest | check_digest | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-3431750-31158 | 3431750 | deck | 1.5 | last meaningful line 0.1 h ago (75/75 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | otc-36918-20837 | 36918 | m8w | 4.3 | last meaningful line 4.0 h ago (9/9 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | otc-755389-31737 | 755389 | rr | 0.1 | last meaningful line 0.0 h ago (240/240 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-790002-28278 | 790002 | chk_in | 0.1 | last meaningful line 0.0 h ago (196/196 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-822708-7050 | 822708 | rr | 0.1 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-839065-15801 | 839065 | rr | 0.0 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-867938-26413 | 867938 | gds | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | peaceful_sanderson | peaceful_sanderson | gds | 0.0 | last meaningful line 0.0 h ago (3/3 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | quirky_meitner | quirky_meitner | m8w | 0.6 | last meaningful line 0.3 h ago (9/9 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | silly_jang | silly_jang | m8w | 0.3 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | sleepy_driscoll | sleepy_driscoll | m8w | 0.9 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | so_748790_short_e1bba1d4db | so_748790_short_e1bba1d4db | generate_abstract | 0.1 | last meaningful line 0.1 h ago (56/56 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_869581_ff_13616 | so_869581_ff_13616 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | so_869581_tt_13616 | so_869581_tt_13616 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | suspicious_beaver | suspicious_beaver | m8w | 4.8 | last meaningful line 4.8 h ago (9/9 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc8 | zen_lamarr | zen_lamarr | m8w | 0.6 | last meaningful line 0.5 h ago (9/9 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-3304919 | dsdv_slice_c1x_C__t8 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.8309 last 0.8333 rows 14 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-2107382 | dsdv_slice_lepw_mu_C__t1 | 5_1_grt | 1.8 | last meaningful line 0.2 h ago (3528/3621 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-801207 | kv3_pv_v1 | tt_setup_measure | 12.9 | last meaningful line 0.3 h ago (39/39 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v1-980074 | kv3_pv_v1 | tt_setup_measure | 12.7 | last meaningful line 0.2 h ago (39/39 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 75.3 |  | NO-DATA: no log found |  |
| epyc9 | ot-rb-3072480-0-check | ot-rb-3072480-0-check | check | 0.7 | last meaningful line 0.1 h ago (326/326 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-1034549-24828 | 1034549 | short | 2.9 | last meaningful line 1.0 h ago (76/76 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| epyc9 | otc-2305466-29456 | 2305466 | deck | 1.6 | last meaningful line 0.0 h ago (86/86 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | otc-2599809-23951 | 2599809 | deck | 1.3 | last meaningful line 0.2 h ago (37/37 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc9 | otc-2920122-13289 | 2920122 | deck | 0.9 | last meaningful line 0.5 h ago (19/19 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc9 | otc-3219972-22887 | 3219972 | short | 0.5 | last meaningful line 0.0 h ago (76/76 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-3378939-7484 | 3378939 | gds | 5.3 | last meaningful line 5.3 h ago (5/5 lines) | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc9 | otc-3386393-29569 | 3386393 | - | 0.3 |  | NO-DATA: no log found |  |
| intel2 | otc-3617216-29464 | 3617216 | dk | 15.7 |  | NO-DATA: empty log |  |
| intel2 | otc-3617218-3863 | 3617218 | dk | 15.7 |  | NO-DATA: empty log |  |
| intel3 | dpkit-serdes__t15__cla3d02796-2899535 | serdes__t15 | abstract_exact | 19.9 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | 5_2_route | 0.4 | last meaningful line 0.0 h ago (2360/2360 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 173.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1007690-28292 | 1007690 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_col_h10_r0_p1__t1__cl574cc59d__pv67036687-2348995 | s2eco-dp_col_h10_r0_p1__t1 | route | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-serdes__t12-2203581 | serdes__t12 | 5_2_route | 24.4 | drt_violations best 457 last 1463 rows 34 | before-window best 496, window best 457 | PROGRESS: drt_violations improved 7.9 % in window |  |
| epyc14 | otc-1425557-18295 | 1425557 | short | 8.0 | last meaningful line 2.0 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 2.9 | repair_TNS best 9.22966e+06 last 9.22966e+06 rows 1094 | before-window best 1.03097e+07, window best 9.22966e+06 | PROGRESS: repair_TNS improved 10.5 % in window |  |
| epyc7 | otc-1854202-29560 | 1854202 | short | 8.9 | last meaningful line 0.9 h ago (75/75 lines) | PROGRESS: log still growing |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 7.5 | last meaningful line 0.8 h ago (97/98 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-gunit__t1-4039094 | gunit__t1 | 5_2_route | 11.3 | drt_violations best 56 last 56 rows 8 | before-window best 95926, window best 56 | PROGRESS: drt_violations improved 99.9 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | 5_2_route | 16.3 | drt_violations best 462674 last 462674 rows 1 | before-window best 462674, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | so_744688_ff_18958 | so_744688_ff_18958 | s2close.queue | 9.0 | last meaningful line 9.0 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 9.01 h < 12 h: silence is not a stall while the CPU w |  |
| intel2 | so_744688_tt_18958 | so_744688_tt_18958 | s2close.queue | 9.0 | last meaningful line 9.0 h ago (4/4 lines) | PROGRESS: computing (1 cores), quiet 9.01 h < 12 h: silence is not a stall while the CPU w |  |
