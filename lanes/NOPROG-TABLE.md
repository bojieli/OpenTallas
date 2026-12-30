# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-29 18:00 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 1, 'YOUNG': 17, 'NO-DATA': 6, 'PROGRESS': 7}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-235702-17672 | 235702 | drc | 83.9 | last meaningful line 29.1 h ago (7/7 lines) | NO-PROGRESS: no new non-iteration log line for 29.1 h | REPORT-ONLY: lane-own kit (DRC-FIX decides; never  |
| epyc13 | heuristic_ramanujan | heuristic_ramanujan | chk_plant | 13.7 | last meaningful line 0.1 h ago (269/269 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc13 | hungry_shannon | hungry_shannon | - | 5.4 |  | NO-DATA: no log found |  |
| epyc13 | kvpvr-v3a1-hold-plan | kvpvr-v3a1-hold-plan | - | 191.4 |  | NO-DATA: no log found |  |
| epyc14 | kvpvr-v3a3-hold-rt | kvpvr-v3a3-hold-rt | - | 190.8 |  | NO-DATA: no log found |  |
| epyc7 | beautiful_varahamihira | beautiful_varahamihira | pg_in | 0.2 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | cranky_hertz | cranky_hertz | chk_new | 2.6 | last meaningful line 0.0 h ago (123/123 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | crazy_booth | crazy_booth | chk_new | 3.0 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | vigilant_gates | vigilant_gates | pg_in | 0.6 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | otc-1322787-11577 | 1322787 | deck | 0.2 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-1234735 | svc_lo_dsdv_svc_rs__t5 | abstract_exact | 34.3 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 4.5 h < 7.5 h |  |
| epyc9 | gifted_poincare | gifted_poincare | - | 93.3 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2-1962084 | s2eco-dp_svc_hi_dsdv_svc_pvso_entry__t2 | - | 4.2 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_rs__t1-708900 | svc_hi_dsdv_svc_rs__t1 | generate_abstract | 18.4 | last meaningful line 0.2 h ago (72/72 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel3 | kvpvr-v3a2-hold | kvpvr-v3a2-hold | - | 191.4 |  | NO-DATA: no log found |  |
| intel3 | otc-1095714-3078 | 1095714 | m8w | 2.8 | last meaningful line 2.5 h ago (9/9 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-1359753-27052 | 1359753 | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel3 | otc-1411845-29028 | 1411845 | m8w | 2.4 | last meaningful line 2.3 h ago (9/9 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| intel3 | otc-1724962-20516 | 1724962 | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-1731929-27863 | 1731929 | m8w | 2.0 | last meaningful line 1.8 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel3 | otc-1942647-20686 | 1942647 | m8w | 1.7 | last meaningful line 1.5 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel3 | otc-2512242-29987 | 2512242 | m8w | 1.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel3 | otc-779388-17907 | 779388 | m8w | 3.2 | last meaningful line 3.0 h ago (9/9 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| intel3 | so_3059322_short_8ce60db626 | so_3059322_short_8ce60db626 | generate_abstract | 0.3 | last meaningful line 0.2 h ago (72/72 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-3270406-26073 | 3270406 | m8w | 8.0 | last meaningful line 7.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.77 h < 12 h: silence is not a stall while the CPU w |  |
| epyc7 | dpkit-dsdv_slice_c1x_C__t4-2549282 | dsdv_slice_c1x_C__t4 | pregrt_ff_hold | 20.9 | repair_TNS best 122891 last 122891 rows 1357 | before-window best 918338, window best 122891 | PROGRESS: repair_TNS improved 86.6 % in window |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t2-1531324 | svc_lo_dsdv_svc_rs__t2 | 5_2_route | 15.7 | drt_violations best 492474 last 492474 rows 1 | before-window best 492474, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc7 | svchirev-grtprobe-t6rsA-3949767 | svchirev-grtprobe-t6rsA | grt | 25.5 | last meaningful line 2.0 h ago (141/142 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t4-1446638 | serdes__t4 | 5_2_route | 31.6 | drt_violations best 818 last 818 rows 31 | before-window best 851, window best 818 | PROGRESS: drt_violations improved 3.9 % in window |  |
| intel3 | otc-1147951-6266 | 1147951 | m8w | 7.9 | last meaningful line 7.8 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.76 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | otc-1255863-2811 | 1255863 | m8w | 7.7 | last meaningful line 7.5 h ago (9/9 lines) | PROGRESS: computing (1 cores), quiet 7.52 h < 12 h: silence is not a stall while the CPU w |  |
