# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 09:30 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'NO-DATA': 39, 'YOUNG': 42, 'KEEP': 25, 'PROGRESS': 12, 'PAUSED': 3}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 33.2 | last meaningful line 20.1 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 28.7 | last meaningful line 16.5 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 16.5 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 62.3 | last meaningful line 28.5 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 28.5 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 40.0 | last meaningful line 24.0 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 24.0 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 32.6 | last meaningful line 20.1 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 52.6 | grt rounds 1 overflow 5:72738 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-605710 | s2eco-dp_kv3_pv_v6n | - | 1.4 |  | NO-DATA: no log found |  |
| epyc10 | so_705112_short_818436bf0b | so_705112_short_818436bf0b | scan | 0.5 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | so_2110085_pg_96153 | so_2110085_pg_96153 | pg_check | 0.7 | last meaningful line 0.3 h ago (36/36 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc14 | adoring_pascal | adoring_pascal | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | determined_mayer | determined_mayer | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-1467948 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.3 | last meaningful line 0.3 h ago (1/1 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2131631 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 0.4 | last meaningful line 0.0 h ago (854/854 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1583295 | svc_lo_dsdv_svc_rs__t3 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9118 last 0.9244 rows 18 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t6-1656297 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 0.2 | last meaningful line 0.0 h ago (560/560 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | eloquent_taussig | eloquent_taussig | - | 0.8 |  | NO-DATA: no log found |  |
| epyc14 | exciting_merkle | exciting_merkle | - | 0.7 |  | NO-DATA: no log found |  |
| epyc14 | gifted_lovelace | gifted_lovelace | - | 0.9 |  | NO-DATA: no log found |  |
| epyc14 | intelligent_germain | intelligent_germain | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | otc-2122280-25008 | 2122280 | drc_t96 | 0.1 | last meaningful line 0.0 h ago (152/152 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3850769-6361 | 3850769 | run | 1.1 | last meaningful line 1.0 h ago (5/5 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | quirky_khorana | quirky_khorana | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | recursing_jemison | recursing_jemison | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | so_1043743_short_457c7ced7c | so_1043743_short_457c7ced7c | - | 0.5 |  | NO-DATA: no log found |  |
| epyc14 | so_444520_pg_23924 | so_444520_pg_23924 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_570116_pg_77893 | so_570116_pg_77893 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_619771_pg_47387 | so_619771_pg_47387 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_621227_pg_80677 | so_621227_pg_80677 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_972297_short_6d47884745 | so_972297_short_6d47884745 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc14 | t87fix-1483904 | t87fix | - | 1.9 |  | NO-DATA: no log found |  |
| epyc14 | vibrant_tharp | vibrant_tharp | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | adoring_meninsky | adoring_meninsky | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | confident_yalow | confident_yalow | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | cool_ishizaka | cool_ishizaka | - | 1.0 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_C-1453688 | kv3_hub_C | 4_1_cts | 3.3 | last meaningful line 1.8 h ago (19953/19953 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 4_1_cts | 3.5 | last meaningful line 1.6 h ago (19887/19887 lines) | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1326399 | kv3_hub_Wi | 3_4_place_resized | 3.3 | last meaningful line 0.3 h ago (690/690 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-977504 | kv3_pv_v2e | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (283/283 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-2836682 | kv3_pv_v3 | 4_1_cts | 0.3 | last meaningful line 0.2 h ago (71/71 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 4_1_cts | 0.5 | last meaningful line 0.1 h ago (79/79 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 20.0 | last meaningful line 4.0 h ago (1394/2405 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 2.4 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-4017596 | s2eco-dp_kv3_pv_v6n | - | 3.7 |  | NO-DATA: no log found |  |
| epyc7 | sad_keldysh | sad_keldysh | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | youthful_morse | youthful_morse | - | 0.6 |  | NO-DATA: no log found |  |
| epyc7 | zealous_shockley | zealous_shockley | - | 0.8 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 1.5 | last meaningful line 0.8 h ago (344/1354 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepw_mus_C__t1-3945695 | s2eco-dp_dsdv_slice_lepw_mus_C__t1 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | bold_noether | bold_noether | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 2.5 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 2.5 | last meaningful line 0.1 h ago (63/63 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 3_3_place_gp | 2.5 | last meaningful line 0.0 h ago (203/203 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 3_3_place_gp | 2.4 | last meaningful line 0.1 h ago (62/62 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.2 | last meaningful line 1.5 h ago (324/331 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 3_3_place_gp | 2.4 | last meaningful line 0.0 h ago (216/216 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 1_2_yosys | 2.2 | last meaningful line 0.0 h ago (412/412 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-506925 | dsdv_slice_c1x_C__t9 | 5_1_grt | 3.3 | last meaningful line 0.2 h ago (1411/2415 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | 3_3_place_gp | 2.4 | last meaningful line 0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-2519906 | dsdv_slice_iq_C__t1 | 3_5_place_dp | 2.1 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 2_4_floorplan_pdn | 2.1 | last meaningful line 0.0 h ago (80/80 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | 1_1_yosys_canonicalize | 1.7 | last meaningful line 0.5 h ago (146/146 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-849450 | kv3_pv_v2e | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3n-891833 | kv3_pv_v3n | 3_3_place_gp | 1.0 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-1119887 | kv3_pv_v3ne | 3_1_place_gp_skip_io | 0.9 | overflow best 0.6531 last 0.6531 rows 16 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v4e-1278160 | kv3_pv_v4e | 3_1_place_gp_skip_io | 0.8 | overflow best 0.7848 last 0.7848 rows 5 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-360006 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 3.4 | last meaningful line 3.0 h ago (331/1344 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | exciting_bardeen | exciting_bardeen | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | festive_hellman | festive_hellman | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | lucid_boyd | lucid_boyd | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | nice_shaw | nice_shaw | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | nifty_ganguly | nifty_ganguly | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-1960276-25041 | 1960276 | s2close.queue | 0.5 | last meaningful line 0.5 h ago (15/15 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-250723-28292 | 250723 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | otc-3082714-17147 | 3082714 | s2close.queue | 4.0 | last meaningful line 4.0 h ago (13/13 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | quirky_lalande | quirky_lalande | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 3.4 | last meaningful line 3.0 h ago (10/10 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc9 | sad_wilbur | sad_wilbur | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | stupefied_bartik | stupefied_bartik | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | trusting_jepsen | trusting_jepsen | - | 0.6 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 36.9 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 57.8 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 57.7 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | otc-2604993-24696 | 2604993 | def | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-2736918-3282 | 2736918 | shorts | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3025493-30552 | 3025493 | shorts | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-4099288-8665 | 4099288 | witness | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-4150256-32718 | 4150256 | witness | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1776911 | col_h9_r0_p1__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-4011034 | col_h9_r0_p1__t1 | 4_1_cts | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-1682344 | col_h9_r0_p1__t1 | 4_1_cts | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2000898-31322 | 2000898 | merged_10 | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2045578-22743 | 2045578 | merged_35 | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2057164-8443 | 2057164 | merged_7 | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2119167-27682 | 2119167 | merged_27 | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2120016-12364 | 2120016 | merged_28 | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2131839-24959 | 2131839 | merged_23 | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2150747-30064 | 2150747 | deck_pin | 2.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2330726-27876 | 2330726 | merged_1 | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 13.8 | drt_violations best 1499 last 1945 rows 24 | before-window best 1634, window best 1499 | PROGRESS: drt_violations improved 8.3 % in window |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 13.1 | last meaningful line 0.1 h ago (1369/1369 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-4133671 | slw_su_c | 5_2_route | 16.2 | drt_violations best 3836 last 3836 rows 5 | before-window best 401117, window best 3836 | PROGRESS: drt_violations improved 99.0 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t6-2305132 | svc_lo_dsdv_svc_rs__t6 | 3_3_place_gp | 27.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t2-3896853 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 32.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 35.8 |  | PAUSED: Docker reports the container paused |  |
