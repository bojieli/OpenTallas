# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-12 22:47 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 3, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 3, 'YOUNG': 117, 'NO-DATA': 43, 'KEEP': 37, 'PROGRESS': 18, 'PAUSED': 29}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 19.3 | last meaningful line 19.3 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 19.3 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-3938335 | sle_ctl | 5_2_route | 23.9 | drt_violations best 2423 last 2423 rows 14 | before-window best 5469, window best 2423 | R5 iteration 10 report: 1595 of | DRT-BOX-STALL: iteration 10 report: 1595 of 3699 markers inside one 100 um box at x850 y300 (>  | REPORT-ONLY: detail route with falling or in-box m |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 25.8 | overflow best 0.2186 last 0.5188 rows 1787 | before-window best 0.2186, window best 0.3563 | NO-PROGRESS: overflow best 0.3563 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 70.4 | last meaningful line 70.3 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 70.3 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc14 | dpkit-kv3_hg_v1__r88f4bfb40-3451524 | kv3_hg_v1__r88f4bfb40 | 5_1_grt | 2.3 | grt rounds 2 overflow 5:65651 -> 10:2181 | GRT-LABEL: DESIGN-FAIL: overflow 2181 at round 10 > 1000 |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-614223 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:35317 -> 10:22553 | GRT-LABEL: DESIGN-FAIL: overflow 22553 at round 10 > 1000 |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-615383 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 3.5 | grt rounds 2 overflow 5:46959 -> 10:39413 | GRT-LABEL: DESIGN-FAIL: overflow 39413 at round 10 > 1000 |  |
| epyc10 | ap-render-dpkit-ot_s81sl_leaf__t16-29660-2813018 | ap-render-dpkit-ot_s81sl_leaf__t16-29660 | dump | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_1_grt | 7.2 | last meaningful line 0.3 h ago (1606/1612 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 5_2_route | 7.2 | drt_violations best 46624 last 46624 rows 1 | YOUNG: evidence 3.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t2_att-645822 | svc_hi_dsdv_svc_rs__t2_att | 2_4_floorplan_pdn | 0.9 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | otc-1489781-10216 | 1489781 | s2close.queue | 3.3 | last meaningful line 3.3 h ago (15/15 lines) | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc10 | otc-2000819-6154 | 2000819 | run_fresh | 0.5 | last meaningful line 0.5 h ago (5/5 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | otc-2272495-32565 | 2272495 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-2426791-7614 | 2426791 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc10 | otc-2832609-10349 | 2832609 | place | 2.2 | last meaningful line 0.1 h ago (580/580 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-633283 | s2eco-dp_hd_lep0N | - | 3.7 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-1579115 | s2eco-dp_ot_s81sl_leaf__t28 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc10 | so_2177160_pg_31345 | so_2177160_pg_31345 | pg_check | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t19_18 | tiles_chainSb_tiles_t19_18 | drt | 0.4 | last meaningful line 0.1 h ago (357/357 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t20_18 | tiles_chainSb_tiles_t20_18 | drt | 0.7 | last meaningful line 0.0 h ago (480/480 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t26_7 | tiles_chainSb_tiles_t26_7 | drt | 0.2 | last meaningful line 0.0 h ago (672/672 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t28_16 | tiles_chainSb_tiles_t28_16 | drt | 0.4 | last meaningful line 0.0 h ago (554/554 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-350786 | cbf_q00_s2 | 5_2_route | 0.8 | last meaningful line 0.2 h ago (265/266 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q11-3470343 | cbf_q11 | 6_report | 37.0 | last meaningful line 0.0 h ago (21/21 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hg_v1__r889141819-3456336 | kv3_hg_v1__r889141819 | 4_1_cts | 2.3 | last meaningful line 0.2 h ago (106/106 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 5_2_route | 17.5 | last meaningful line 0.2 h ago (402/403 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-3434061 | ot_s81sl_leaf__t44 | 5_2_route | 2.4 | drt_violations best 35143 last 35143 rows 1 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-391113 | sle_ctl | 4_1_cts | 0.8 | last meaningful line 0.0 h ago (15366/15367 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | pregrt_ff_hold | 35.3 | repair_TNS best 914.461 last 914.461 rows 741 | YOUNG: stage 0.4 h < 1 h |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1886602 | slw_fe_v2 | postcts_gate_FF | 5.2 | last meaningful line 0.1 h ago (37/37 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1281686 | slw_hc3 | 6_report | 38.9 | last meaningful line 0.0 h ago (154/154 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3378078 | svc_hi_dsdv_svc_pvso_entry__t1 | 3_5_place_dp | 2.4 | last meaningful line 0.1 h ago (173/173 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | otc-1129118-1001 | 1129118 | winroute | 0.1 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1155218-2125 | 1155218 | combo.TT | 0.0 | last meaningful line 0.0 h ago (36/36 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1162350-13815 | 1162350 | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1179727-27670 | 1179727 | reduce | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1183496-4070 | 1183496 | hook | 0.0 |  | NO-DATA: empty log |  |
| epyc14 | otc-1189895-4278 | 1189895 | TC-trial.odb | 0.0 | last meaningful line 0.0 h ago (35/35 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-263748-31065 | 263748 | scan | 0.9 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-284028-5442 | 284028 | run | 0.9 | last meaningful line 0.0 h ago (6685/6686 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-285873-5975 | 285873 | run | 0.9 | last meaningful line 0.2 h ago (9951/9951 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 50.0 |  | NO-DATA: no log found |  |
| epyc14 | otc-3085571-27050 | 3085571 | trial | 2.8 | last meaningful line 0.7 h ago (1422/1423 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-334507-28716 | 334507 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (375/389 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-3374709-19685 | 3374709 | validate | 2.4 | last meaningful line 0.7 h ago (1320/1321 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-3405756-725 | 3405756 | 5_1_grt | 2.4 | grt_hold_TNS best 885579 last 885579 rows 6 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-3499164-12349 | 3499164 | validate | 2.3 | last meaningful line 0.2 h ago (1788/1788 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc14 | otc-355355-4002 | 355355 | trial | 0.9 | last meaningful line 0.1 h ago (406/407 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc14 | otc-847514-26892 | 847514 | grt | 0.4 | last meaningful line 0.0 h ago (190/190 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-884569 | s2eco-dp_slw_hc2 | - | 31.3 |  | NO-DATA: no log found |  |
| epyc14 | so_687398_ff_25167 | so_687398_ff_25167 | signoff_stage2_20261213_060910 | 0.6 |  | NO-DATA: empty log |  |
| epyc14 | so_687398_tt_25167 | so_687398_tt_25167 | signoff_stage2_20261213_060910 | 0.6 |  | NO-DATA: empty log |  |
| epyc14 | so_693041_ff_7429 | so_693041_ff_7429 | signoff_stage2_20261213_060926 | 0.6 |  | NO-DATA: empty log |  |
| epyc14 | so_693041_tt_7429 | so_693041_tt_7429 | signoff_stage2_20261213_060926 | 0.6 |  | NO-DATA: empty log |  |
| epyc14 | so_844909_ff_87988 | so_844909_ff_87988 | signoff_stage2_20261213_060904 | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | so_844909_tt_87988 | so_844909_tt_87988 | signoff_stage2_20261213_060904 | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | so_846030_ff_75297 | so_846030_ff_75297 | signoff_stage2_20261213_060908 | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | so_846030_tt_75297 | so_846030_tt_75297 | signoff_stage2_20261213_060908 | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | so_910308_ff_79174 | so_910308_ff_79174 | signoff_stage2_20261213_060944 | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | so_910308_tt_79174 | so_910308_tt_79174 | signoff_stage2_20261213_060944 | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | so_912444_ff_90701 | so_912444_ff_90701 | signoff_stage2_20261213_060934 | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | so_912444_tt_90701 | so_912444_tt_90701 | signoff_stage2_20261213_060934 | 0.4 |  | NO-DATA: empty log |  |
| epyc14 | so_915817_tt_97757 | so_915817_tt_97757 | signoff_stage2_20261213_060948 | 0.4 |  | NO-DATA: empty log |  |
| epyc7 | acl-3208533 | acl | s2close.queue | 1.9 | last meaningful line 0.7 h ago (4/4 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc7 | ap-render-dpkit-kv3_pv_v6e-391156-1841616 | ap-render-dpkit-kv3_pv_v6e-391156 | 5_2_route | 0.0 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | ap-render-dpkit-kv3_pv_v6ne-1231755-1890900 | ap-render-dpkit-kv3_pv_v6ne-1231755 | 5_1_grt | 0.0 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-cbf_q00_s2-2301298 | cbf_q00_s2 | 3_4_place_resized | 2.5 | last meaningful line 0.1 h ago (21/21 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv-1696053 | kv3_pv | 3_1_place_gp_skip_io | 0.1 | overflow best 0.6832 last 0.6832 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 4.2 | last meaningful line 1.5 h ago (380/381 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v12e-2168316 | kv3_pv_v12e | 5_1_grt | 16.6 | last meaningful line 0.0 h ago (358/362 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 4_1_cts | 16.9 | last meaningful line 0.7 h ago (114/114 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v2-1536702 | kv3_pv_v2 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.7418 last 0.7418 rows 20 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 4.2 | last meaningful line 0.2 h ago (390/391 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v4n-1182338 | kv3_pv_v4n | 5_1_grt | 3.1 | last meaningful line 1.6 h ago (360/1371 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 3.1 | last meaningful line 0.0 h ago (149/149 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_2_route | 3.7 | last meaningful line 0.0 h ago (208/208 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6ne-1231755 | kv3_pv_v6ne | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_1_grt | 3.7 | last meaningful line 0.0 h ago (1477/1496 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | 5_1_grt | 3.1 | last meaningful line 0.1 h ago (227/227 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_1_grt | 3.1 | last meaningful line 0.0 h ago (1565/1565 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 3.4 | last meaningful line 0.2 h ago (2485/2486 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc7 | otc-1470220-11410 | 1470220 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (11/11 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | otc-1480159-28500 | 1480159 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc7 | otc-1688434-20722 | 1688434 | winroute | 0.1 | last meaningful line 0.0 h ago (244/244 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1689735-32225 | 1689735 | run | 0.1 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1717389-30479 | 1717389 | validate | 2.8 | last meaningful line 0.2 h ago (2296/2296 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-1730120-28796 | 1730120 | openroad | 2.8 | last meaningful line 0.2 h ago (67/67 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-1732988-31921 | 1732988 | openroad | 2.8 | last meaningful line 0.2 h ago (68/68 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-1774120-31183 | 1774120 | 5_1_grt | 2.8 | last meaningful line 2.1 h ago (229/229 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc7 | otc-1777936-15153 | 1777936 | winroute | 0.1 | last meaningful line 0.0 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1778420-29471 | 1778420 | winroute | 0.1 | last meaningful line 0.0 h ago (292/292 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1823469-4169 | 1823469 | session | 0.1 | last meaningful line 0.0 h ago (30/30 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1837622-15507 | 1837622 | padnets | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-1844792-23181 | 1844792 | run | 2.7 | last meaningful line 0.7 h ago (248/248 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-1854480-4773 | 1854480 | run | 2.7 | last meaningful line 0.1 h ago (243/243 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | otc-1867637-11447 | 1867637 | winroute | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 2.4 | last meaningful line 0.2 h ago (193/193 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | otc-2482716-18522 | 2482716 | run | 2.4 | last meaningful line 0.0 h ago (11206/11206 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-1040171 | s2eco-dp_kv3_pc_v1 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-kv3_hub_Wi-4168762 | kv3_hub_Wi | 4_1_cts | 71.3 | last meaningful line 0.0 h ago (111/111 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | ot-rb-2157759-0-digest | ot-rb-2157759-0-digest | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-2215386-21751 | 2215386 | session | 0.1 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | otc-2261226-12455 | 2261226 | padnets | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2275748-30127 | 2275748 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-2275749-7370 | 2275749 | s2close.queue | 0.0 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-459266 | s2eco-dp_kv3_pc_v1 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc8 | so_2156212_ff_52636 | so_2156212_ff_52636 | s2close.queue | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2156212_tt_52636 | so_2156212_tt_52636 | s2close.queue | 0.1 | last meaningful line 0.0 h ago (68/68 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2157759_ff_61043 | so_2157759_ff_61043 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | so_2157759_tt_61043 | so_2157759_tt_61043 | s2close.queue | 0.1 | last meaningful line 0.1 h ago (114/114 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t12_10 | tiles_chainSb_tiles_t12_10 | drt | 0.8 | last meaningful line 0.0 h ago (685/685 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t14_24 | tiles_chainSb_tiles_t14_24 | drt | 0.3 | last meaningful line 0.0 h ago (868/868 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t26_3 | tiles_chainSb_tiles_t26_3 | drt | 0.0 | last meaningful line -0.0 h ago (531/531 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t27_12 | tiles_chainSb_tiles_t27_12 | drt | 0.3 | last meaningful line 0.0 h ago (700/700 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t6_15 | tiles_chainSb_tiles_t6_15 | drt | 0.2 | last meaningful line 0.0 h ago (560/560 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t7_12 | tiles_chainSb_tiles_t7_12 | drt | 0.3 | last meaningful line 0.0 h ago (717/717 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | ap-render-otc-897259-4883-573675 | ap-render-otc-897259-4883 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-prd-s2eco-dp_ot_s81sl_leaf__t43-4070440-574622 | ap-render-prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | ap-render-prd-s2eco-dp_ot_s81sl_leaf__t43-4070870-575177 | ap-render-prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | dump | 0.1 | last meaningful line 0.1 h ago (16/16 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | ap-render-prd-s2eco-dp_ot_s81sl_leaf__t56-4070667-575020 | ap-render-prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kit-2851217 | kit | generate_abstract | 14.2 | last meaningful line 0.1 h ago (80/80 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-132161-62 | 132161 | s2close.queue | 0.6 | last meaningful line 0.6 h ago (13/13 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | otc-209242-24075 | 209242 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-2637441-4255 | 2637441 | stage2 | 1.5 | last meaningful line 1.0 h ago (6/6 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | otc-338368-6572 | 338368 | short | 0.4 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-354369-7205 | 354369 | tt | 0.4 | last meaningful line 0.2 h ago (1456/1456 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-387044-29524 | 387044 | short | 0.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | otc-3943252-21954 | 3943252 | 5_1_grt | 0.9 | last meaningful line 0.1 h ago (193/193 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | otc-499692-17598 | 499692 | short | 0.2 | last meaningful line 0.2 h ago (5/5 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-549519-21674 | 549519 | winroute | 0.2 | last meaningful line 0.0 h ago (373/373 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-554364-457 | 554364 | short | 0.2 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-583656-32700 | 583656 | winroute | 0.1 | last meaningful line 0.0 h ago (270/270 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-625567-3265 | 625567 | winroute | 0.1 | last meaningful line 0.0 h ago (88/88 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-662509-9618 | 662509 | winroute | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | otc-832007-32071 | 832007 | - | 2.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-3907869 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 3.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-4133757 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635440 | s2eco-dp_ot_s81sl_leaf__t3 | - | 9.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2438870 | s2eco-dp_slw_su_c | - | 5.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-3348091 | s2eco-dp_slw_su_c | - | 9.6 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-273917 | s2eco-eng__t1 | route | 0.3 | last meaningful line 0.0 h ago (144/144 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_2817027_short_c72fd9380e | so_2817027_short_c72fd9380e | - | 0.3 |  | NO-DATA: no log found |  |
| epyc9 | so_381735_short_75cba0c7ea | so_381735_short_75cba0c7ea | generate_abstract | 0.3 | last meaningful line 0.1 h ago (80/80 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | so_598906_ff_76664 | so_598906_ff_76664 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_598906_tt_76664 | so_598906_tt_76664 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chainSb_tiles_t10_24 | tiles_chainSb_tiles_t10_24 | drt | 1.1 | last meaningful line 0.1 h ago (678/678 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t12_16 | tiles_chainSb_tiles_t12_16 | drt | 0.2 | last meaningful line 0.0 h ago (515/515 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t13_16 | tiles_chainSb_tiles_t13_16 | drt | 0.7 | last meaningful line 0.0 h ago (695/695 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t16_2 | tiles_chainSb_tiles_t16_2 | drt | 0.0 | last meaningful line 0.0 h ago (1017/1017 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t25_22 | tiles_chainSb_tiles_t25_22 | drt | 0.4 | last meaningful line 0.0 h ago (635/635 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t28_23 | tiles_chainSb_tiles_t28_23 | drt | 0.1 | last meaningful line 0.0 h ago (439/439 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2817333 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.4 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2870779 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 0.4 | overflow best 0.8641 last 0.8641 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | 6_report | 20.5 | last meaningful line 0.2 h ago (161/161 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1380220 | kv3_hub_C | 3_3_place_gp | 0.7 | last meaningful line 0.0 h ago (365/365 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pv_v3e-886719 | kv3_pv_v3e | 5_1_grt | 23.6 | last meaningful line 0.8 h ago (417/1434 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2570529 | ot_s81sl_leaf__t75 | 5_2_route | 0.4 | last meaningful line 0.1 h ago (178/178 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | serdes_final_bind | 90.8 | last meaningful line 0.8 h ago (11/11 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| intel2 | otc-688703-16306 | 688703 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-853145-1659 | 853145 | - | 0.0 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 22.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-1145754-6597 | 1145754 | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-632298-29691 | 632298 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p6__t1__pv082a7609-2729319 | col_h9_r0_p6__t1 | abstract_exact | 45.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | prd-s2eco-col_h9_r1__t1__cl49d7a23e__pv3a0a8b60-2450519 | s2eco-col_h9_r1__t1 | - | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_440707_short_a8b459f2b2 | so_440707_short_a8b459f2b2 | abstract_exact | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3799484 | s2eco-dp_col_h9_r0_p2__t1 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-2476906 | s2eco-dp_col_h9_r0_p5__t1 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r1__t1__cl49d7a23e__pv49636389-3758542 | s2eco-dp_col_h9_r1__t1 | s2close.queue | 20.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 3_5_place_dp | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 1.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 8.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | abstract_exact | 13.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 5_1_grt | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 13.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 12.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 12.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 13.3 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 12.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel3 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 49.0 | last meaningful line 0.3 h ago (345/346 lines) | PROGRESS: log still growing |  |
| epyc10 | dpkit-ot_s81sl_leaf__t16-29660 | ot_s81sl_leaf__t16 | 3_3_place_gp | 69.5 | last meaningful line 0.7 h ago (144/144 lines) | PROGRESS: log still growing |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 20.5 | last meaningful line 4.3 h ago (5/5 lines) | PROGRESS: log still growing |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 20.5 | last meaningful line 5.3 h ago (4/4 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 4_1_cts | 30.7 | last meaningful line 0.0 h ago (4210/4210 lines) | PROGRESS: log still growing |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | 5_2_route | 33.3 | drt_violations best 59027 last 59027 rows 1 | before-window best 59027, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 9.4 | last meaningful line 1.2 h ago (12/12 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 71.5 | last meaningful line 0.1 h ago (68/68 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 48.4 | last meaningful line 0.0 h ago (924/924 lines) | PROGRESS: log still growing |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 20.5 | last meaningful line 5.3 h ago (4/4 lines) | PROGRESS: log still growing |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 20.5 | last meaningful line 5.3 h ago (4/4 lines) | PROGRESS: log still growing |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 20.5 | last meaningful line 5.3 h ago (4/4 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 19.3 | drt_violations best 115778 last 115778 rows 1 | before-window best 115778, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 19.5 | drt_violations best 115365 last 115365 rows 1 | before-window best 115365, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 19.3 | drt_violations best 112371 last 112371 rows 1 | before-window best 112371, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 19.8 | drt_violations best 120741 last 120741 rows 1 | before-window best 120741, window best - | PROGRESS: no new drt_violations row, but other log lines are new |  |
| intel2 | dpkit-kv3_pv_v6n-801631 | kv3_pv_v6n | 4_1_cts | 23.6 | last meaningful line 0.1 h ago (72/72 lines) | PROGRESS: log still growing |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 20.5 | last meaningful line 2.8 h ago (8/8 lines) | PROGRESS: log still growing |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-1088547 | s2eco-dp_kv3_pc_v1 | - | 5.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3992344 | s2eco-dp_kv3_pc_v1 | - | 4.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-1817721 | s2eco-dp_kv3_pc_v1 | - | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-976741 | s2eco-dp_ot_s81sl_leaf__t54 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-1405002 | s2eco-dp_ot_s81sl_leaf__t62 | - | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-sigcol-pv74ebbc00-3644247 | s2eco-sigcol-pv74ebbc00 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t4_att-3328757 | svc_hi_dsdv_svc_rs__t4_att | 5_1_grt | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-679804-8495 | 679804 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-680153-27621 | 680153 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-680342-15537 | 680342 | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 33.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-3843571 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-237709 | s2eco-dp_ot_s81sl_leaf__t12 | - | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3612500 | s2eco-dp_ot_s81sl_leaf__t12 | - | 3.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | acl-754008 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi-2814781 | kv3_hgi | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | 5_1_grt | 2.0 | last meaningful line 0.3 h ago (380/1389 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v1__cl42bc8b12-2816241 | kv3_hgi_v1 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (380/1387 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | 5_1_grt | 2.0 | last meaningful line 1.2 h ago (379/1392 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-2820440 | kv3_hgi_v5 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (386/388 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v5-3148360 | kv3_hgi_v5 | 4_1_cts | 1.2 | last meaningful line 0.0 h ago (157/157 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-kv3_hgi_v8-2821008 | kv3_hgi_v8 | 5_1_grt | 1.2 | last meaningful line 0.3 h ago (394/1401 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t31-3820554 | ot_s81sl_leaf__t31 | 5_1_grt | 1.2 | last meaningful line 0.8 h ago (161/161 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | dpkit-ot_s81sl_leaf__t58-3971100 | ot_s81sl_leaf__t58 | 5_1_grt | 0.9 | last meaningful line 0.6 h ago (162/162 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-444211-24925 | 444211 | merged_1 | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-595282-21028 | 595282 | macros_only_0 | 0.5 | last meaningful line 0.1 h ago (185/185 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | otc-597073-23096 | 597073 | landing | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-cbx_q10__cl89936551-7f8354c2 | s2eco-cbx_q10 | sqh_s2 | 0.9 | last meaningful line 0.8 h ago (6/6 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel3 | prd-s2eco-dp_coll_core-421235 | s2eco-dp_coll_core | - | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
