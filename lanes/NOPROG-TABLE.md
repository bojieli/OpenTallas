# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-18 10:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 6, 'GRT-LABEL': 1, 'YOUNG': 64, 'NO-DATA': 29, 'KEEP': 22, 'PROGRESS': 12, 'PAUSED': 1}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t1-1561730 | svc_hi_dsdv_svc_rs__t1 | 3_5_place_dp | 33.9 | last meaningful line 20.1 h ago (86/86 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc10 | dpkit-svc_lo_dsdv_svc_rs__t3-3195724 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 29.4 | last meaningful line 17.3 h ago (15371/15371 lines) | NO-PROGRESS: no new non-iteration log line for 17.3 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| epyc14 | otc-3468503-21646 | 3468503 | stats_before | 63.1 | last meaningful line 28.6 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 28.6 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc14 | otc-3566731-4650 | 3566731 | stats_before | 40.7 | last meaningful line 24.1 h ago (5/5 lines) | NO-PROGRESS: no new non-iteration log line for 24.1 h | REPORT-ONLY: lane-own kit (KV-PV-TRIM decides; nev |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1396890 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 33.4 | last meaningful line 20.1 h ago (99/99 lines) | NO-PROGRESS: no new non-iteration log line for 20.1 h | REPORT-ONLY: lane-own kit (S81-SVC-OWNER decides;  |
| intel3 | dpkit-sle_st_a_v2__pv4242de79-2464174 | sle_st_a_v2 | 5_2_route | 43.7 | drt_violations best 2220 last 2830 rows 23 | before-window best 2220, window best 2830 | NO-PROGRESS: drt_violations best 2830 vs 2220 before window: < 2 % in 7.5 h | REPORTED (cancel next pass) |
| epyc8 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3771023 | dsdv_slice_lepe_nh_mus_C__t1 | 5_1_grt | 53.3 | grt rounds 1 overflow 5:72738 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | otc-2093286-22041 | 2093286 | s2close.queue | 0.4 | last meaningful line 0.3 h ago (12/12 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pv_v6n-605710 | s2eco-dp_kv3_pv_v6n | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t1-3009888 | dsdv_slice_c1x_C__t1 | sdc_lint | 0.1 | last meaningful line 0.1 h ago (1/1 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | modest_mirzakhani | modest_mirzakhani | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | objective_blackburn | objective_blackburn | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2751348-11343 | 2751348 | drc_after | 0.2 | last meaningful line 0.2 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2751577-28122 | 2751577 | drc_after | 0.2 | last meaningful line 0.2 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2833309-10158 | 2833309 | drc_before | 0.2 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-2845608-29650 | 2845608 | drc_before | 0.2 | last meaningful line 0.1 h ago (202/202 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-3255441-18339 | 3255441 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-1467948 | dsdv_slice_c1x_C__t3 | selrange | 1.1 |  | NO-DATA: empty log |  |
| epyc14 | dpkit-dsdv_slice_c1x_C__t3-2131631 | dsdv_slice_c1x_C__t3 | sdc_lint | 0.8 | last meaningful line 0.8 h ago (1/1 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1-3110125 | kv3_pv_v1 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (397/397 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v1n-3686993 | kv3_pv_v1n | port_bind | 0.2 | last meaningful line 0.0 h ago (1/1 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2-3018371 | kv3_pv_v2 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (399/399 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2n-4093589 | kv3_pv_v2n | 1_2_yosys | 0.1 | last meaningful line 0.0 h ago (328/328 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v3n-26355 | kv3_pv_v3n | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (58/58 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v4e-9211 | kv3_pv_v4e | 1_2_yosys | 0.0 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v4ne-3681840 | kv3_pv_v4ne | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (263/263 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5-3684805 | kv3_pv_v5 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (265/265 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5n-3445758 | kv3_pv_v5n | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6-3537919 | kv3_pv_v6 | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (259/259 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6n-3111367 | kv3_pv_v6n | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (496/496 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v6ne-3447093 | kv3_pv_v6ne | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v7-3113227 | kv3_pv_v7 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (507/507 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v7e-3692455 | kv3_pv_v7e | 2_1_floorplan | 0.2 | last meaningful line 0.1 h ago (298/298 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v8-3116218 | kv3_pv_v8 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.0 h ago (455/455 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t2-1298555 | svc_lo_dsdv_svc_rs__t2 | 3_4_place_resized | 1.1 | last meaningful line 0.1 h ago (1007/1007 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-svc_lo_dsdv_svc_rs__t3-1583295 | svc_lo_dsdv_svc_rs__t3 | 3_3_place_gp | 1.0 | overflow best 0.8702 last 0.8705 rows 6 | YOUNG: stage 0.5 h < 1 h |  |
| epyc14 | dplhang2-neg_bins | dplhang2-neg_bins | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | exciting_merkle | exciting_merkle | - | 1.5 |  | NO-DATA: no log found |  |
| epyc14 | gifted_lovelace | gifted_lovelace | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | intelligent_germain | intelligent_germain | - | 1.4 |  | NO-DATA: no log found |  |
| epyc14 | otc-12839-3965 | 12839 | drc_after | 0.1 | last meaningful line 0.0 h ago (171/171 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2122280-25008 | 2122280 | drc_t96 | 0.8 | last meaningful line 0.5 h ago (225/225 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-2605452-9459 | 2605452 | drc_t96 | 0.6 | last meaningful line 0.5 h ago (217/217 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-2638751-29856 | 2638751 | drc_t96 | 0.6 | last meaningful line 0.5 h ago (204/204 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc14 | otc-3850769-6361 | 3850769 | run | 1.9 | last meaningful line 0.3 h ago (32/32 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc14 | otc-68033-10274 | 68033 | drc_t96 | 0.0 | last meaningful line 0.0 h ago (95/95 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | recursing_jemison | recursing_jemison | - | 1.7 |  | NO-DATA: no log found |  |
| epyc14 | t87fix-1483904 | t87fix | - | 2.7 |  | NO-DATA: no log found |  |
| epyc7 | adoring_meninsky | adoring_meninsky | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | cool_ishizaka | cool_ishizaka | - | 1.8 |  | NO-DATA: no log found |  |
| epyc7 | dpkit-kv3_hub_C-1453688 | kv3_hub_C | 4_1_cts | 4.0 | last meaningful line 2.5 h ago (19953/19953 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_C-850774 | kv3_hub_C | 4_1_cts | 4.3 | last meaningful line 2.4 h ago (19887/19887 lines) | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1326399 | kv3_hub_Wi | 3_5_place_dp | 4.1 | last meaningful line 0.0 h ago (140/140 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2e-977504 | kv3_pv_v2e | 5_1_grt | 1.4 | last meaningful line 0.1 h ago (1541/1547 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2ne-90580 | kv3_pv_v2ne | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (87/87 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3-2836682 | kv3_pv_v3 | 4_1_cts | 1.1 | last meaningful line 0.1 h ago (9685/9685 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1848788 | kv3_pv_v4n | 5_1_grt | 1.3 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-1959111 | svc_lo_dsdv_svc_rs__t7 | 5_1_grt | 20.8 | last meaningful line 4.8 h ago (1394/2405 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dplhang2-E_negotiation | dplhang2-E_negotiation | - | 3.1 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pv_v6n-4017596 | s2eco-dp_kv3_pv_v6n | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | youthful_morse | youthful_morse | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | zealous_shockley | zealous_shockley | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-362885 | dsdv_slice_lepw_mus_C__t1 | 5_2_route | 2.3 | last meaningful line 0.0 h ago (382/382 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-461490-15466 | 461490 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | prd-s2eco-dp_dsdv_slice_lepw_mus_C__t1-3945695 | s2eco-dp_dsdv_slice_lepw_mus_C__t1 | s2close.queue | 0.8 | last meaningful line 0.8 h ago (6/6 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | bold_noether | bold_noether | - | 1.8 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t10-1832229 | dsdv_slice_c1x_C__t10 | 3_3_place_gp | 3.2 | overflow best 0.1967 last 0.1967 rows 113 | YOUNG: stage 0.8 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1681218 | dsdv_slice_c1x_C__t4 | 3_5_place_dp | 3.3 | last meaningful line 0.0 h ago (39/39 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t4-1704661 | dsdv_slice_c1x_C__t4 | 3_5_place_dp | 3.3 | last meaningful line 0.0 h ago (69/69 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t5-1918673 | dsdv_slice_c1x_C__t5 | 3_5_place_dp | 3.2 | last meaningful line 0.0 h ago (50/50 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t6-686678 | dsdv_slice_c1x_C__t6 | 5_1_grt | 3.9 | last meaningful line 2.3 h ago (324/333 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t7-1959878 | dsdv_slice_c1x_C__t7 | 3_4_place_resized | 3.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t8-2422771 | dsdv_slice_c1x_C__t8 | 3_3_place_gp | 2.9 | last meaningful line 0.0 h ago (66/66 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-506925 | dsdv_slice_c1x_C__t9 | 5_1_grt | 4.1 | last meaningful line 1.0 h ago (1411/2420 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c3x_C__t1-1876349 | dsdv_slice_c3x_C__t1 | 3_4_place_resized | 3.2 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_iq_C__t1-2519906 | dsdv_slice_iq_C__t1 | 4_1_cts | 2.9 | last meaningful line 0.2 h ago (67/67 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_kv512_C__t1-2481705 | dsdv_slice_kv512_C__t1 | 3_5_place_dp | 2.9 | last meaningful line 0.5 h ago (57/57 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_lepe_mu_C__t1-2548194 | dsdv_slice_lepe_mu_C__t1 | 3_3_place_gp | 2.9 | overflow best 0.6127 last 0.7256 rows 52 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-dsdv_slice_lepw_mu_C__t1-3545277 | dsdv_slice_lepw_mu_C__t1 | 1_2_yosys | 2.4 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v2e-849450 | kv3_pv_v2e | 3_5_place_dp | 1.7 | repair_Remaining best 496916 last 496916 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc9 | dpkit-kv3_pv_v3n-891833 | kv3_pv_v3n | 3_5_place_dp | 1.7 | last meaningful line 0.0 h ago (60/60 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v3ne-1119887 | kv3_pv_v3ne | 3_4_place_resized | 1.6 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-kv3_pv_v4e-1278160 | kv3_pv_v4e | 3_3_place_gp | 1.5 | overflow best 0.0991 last 0.0991 rows 46 | YOUNG: stage 0.5 h < 1 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-360006 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 4.2 | last meaningful line 3.7 h ago (331/1344 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | exciting_bardeen | exciting_bardeen | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | festive_hellman | festive_hellman | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | lucid_boyd | lucid_boyd | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | nifty_ganguly | nifty_ganguly | - | 1.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-3082714-17147 | 3082714 | s2close.queue | 4.8 | last meaningful line 4.8 h ago (13/13 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-1955181 | s2eco-dp_ot_s81sl_leaf__t56 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | quirky_lalande | quirky_lalande | - | 1.1 |  | NO-DATA: no log found |  |
| epyc9 | quizzical_ganguly | quizzical_ganguly | launch | 4.1 | last meaningful line 3.8 h ago (10/10 lines) | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | sad_wilbur | sad_wilbur | - | 1.2 |  | NO-DATA: no log found |  |
| epyc9 | stupefied_bartik | stupefied_bartik | - | 1.3 |  | NO-DATA: no log found |  |
| epyc9 | trusting_jepsen | trusting_jepsen | - | 1.3 |  | NO-DATA: no log found |  |
| intel3 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-367347 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 4_1_cts | 11.2 | last meaningful line 2.0 h ago (9062/9062 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| intel3 | jolly_chatterjee | jolly_chatterjee | - | 8.8 |  | NO-DATA: no log found |  |
| intel3 | otc-2980636-19193 | 2980636 | 5_1_grt | 3.3 | last meaningful line 2.1 h ago (288/1301 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| intel3 | otc-663479-20796 | 663479 | - | 5.1 |  | NO-DATA: no log found |  |
| intel3 | so_2885384_short_a2e18a616c | so_2885384_short_a2e18a616c | generate_abstract | 0.1 | last meaningful line 0.0 h ago (57/57 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3237245-2787 | 3237245 | extract | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3247539-801 | 3247539 | extract | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3248811-20870 | 3248811 | extract | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-1644859 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 37.7 |  | KEEP: dpkit-svc_lo_dsdv_svc_rs__t3-1644859	S81-SVC-OWNER	KEEP 12-17 09:19 PST e7 cap20 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t3-3148405 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 58.6 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t7-3416314 | svc_lo_dsdv_svc_rs__t7 | 3_5_place_dp | 58.4 |  | KEEP: S81-SVC-STACK13/	S81-SVC-HPWL-CLASS-1215	COORD 12-16: svc_lo stack13 rs__t3/t5/t |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-1776911 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pv697f40c9-4011034 | col_h9_r0_p1__t1 | 4_1_cts | 2.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-1682344 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2000898-31322 | 2000898 | merged_32 | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2057164-8443 | 2057164 | shorts | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2119167-27682 | 2119167 | shorts | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2120016-12364 | 2120016 | shorts | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2131839-24959 | 2131839 | parent_only_44 | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2150747-30064 | 2150747 | deck_pin | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | otc-2330726-27876 | 2330726 | deck_pin | 3.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-5c8f2166-3107069 | 5c8f2166 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvd8c0565f-1852284 | col_h10_r0_p4__t1 | 6_1_fill | 17.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | otc-3218685-20516 | 3218685 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r0_p1__t1__cl911743eb-1700881 | s2eco-col_h10_r0_p1__t1 | - | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pv418d3dc0-3599414 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | prd-s2eco-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-3587509 | s2eco-col_h10_r2__t1 | - | 9.7 |  | KEEP: col_h10_r2__t1__cl1f5d6c2a__pvf1512c16	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc7 | dpkit-kv3_pv_v6-2512015 | kv3_pv_v6 | 5_2_route | 14.5 | drt_violations best 1499 last 8753 rows 26 | before-window best 1514, window best 1499 | PROGRESS: drt_violations: falling inside the active iteration (8753 -> 7809) |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8e7d31598-3620887 | s2eco-dp_kv3_pc_v1 | route | 13.9 | last meaningful line 0.4 h ago (1375/1375 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-slw_su_c__cl19bb38ef-4133671 | slw_su_c | 5_2_route | 17.0 | drt_violations best 1249 last 1249 rows 8 | before-window best 401117, window best 1249 | PROGRESS: drt_violations improved 99.7 % in window |  |
| intel3 | dpkit-kv3_hg_v1p5-4133204 | kv3_hg_v1p5 | stage1 | 48.1 | last meaningful line 7.8 h ago (3/3 lines) | PROGRESS: computing (1 cores), quiet 7.84 h < 12 h: silence is not a stall while the CPU w |  |
| intel3 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-412631 | kv3_pc_v1 | 5_2_route | 18.7 | drt_violations best 9 last 9 rows 29 | before-window best 22, window best 9 | PROGRESS: drt_violations improved 59.1 % in window |  |
| intel3 | dpkit-kv3_pv-2013867 | kv3_pv | generate_abstract | 23.4 | last meaningful line 0.4 h ago (57/57 lines) | PROGRESS: log still growing |  |
| intel3 | dpkit-kv3_pv_v3ne-1962055 | kv3_pv_v3ne | 5_2_route | 35.0 | drt_violations best 8941 last 8941 rows 3 | before-window best 115460, window best 8941 | PROGRESS: drt_violations improved 92.3 % in window |  |
| intel3 | otc-1416003-10650 | 1416003 | 5_1_grt | 18.1 | grt_hold_TNS best 469092 last 469092 rows 43 | before-window best 947171, window best 469092 | PROGRESS: grt_hold_TNS improved 50.5 % in window |  |
| intel3 | otc-3563123-16305 | 3563123 | route | 8.9 | last meaningful line 0.7 h ago (320/320 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3564363-15014 | 3564363 | route | 8.9 | last meaningful line 0.4 h ago (433/433 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567087-6065 | 3567087 | 5_1_grt | 8.9 | last meaningful line 3.1 h ago (2401/3418 lines) | PROGRESS: log still growing |  |
| intel3 | otc-3567988-9997 | 3567988 | route | 8.9 | last meaningful line 0.2 h ago (307/307 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-dsdv_slice_c1x_C__t6-3442530 | dsdv_slice_c1x_C__t6 | 5_1_grt | 36.6 |  | PAUSED: Docker reports the container paused |  |
