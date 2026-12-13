# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-13 01:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'NO-PROGRESS': 4, 'UNSIGNABLE': 1, 'GRT-LABEL': 3, 'YOUNG': 137, 'NO-DATA': 46, 'KEEP': 47, 'PROGRESS': 19, 'PAUSED': 17}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc10 | otc-1773186-3467 | 1773186 | s2close.queue | 21.8 | last meaningful line 20.2 h ago (11/11 lines) | NO-PROGRESS: no new non-iteration log line for 20.2 h | REPORT-ONLY: lane-own kit (S81-WIDEN-BIND decides; |
| epyc14 | otc-3405756-725 | 3405756 | run | 4.9 | repair_TNS best 778341 last 778341 rows 6 | UNSIGNABLE: 5_1_grt.tmp.log latest setup WNS -334.43 ps (< -300, gate TT >= -42); job age 4. | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc8 | dpkit-svc_lo_dsdv_svc_rs__t7-370860 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 36.0 | overflow best 0.2268 last 0.4589 rows 3453 | before-window best 0.2268, window best 0.3752 | NO-PROGRESS: overflow best 0.3752 vs 0.2268 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (S81-SVC-PLANROWS decide |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-1418156 | svc_lo_dsdv_svc_rs__t1 | 3_3_place_gp | 28.3 | overflow best 0.2186 last 0.417 rows 1998 | before-window best 0.2186, window best 0.3563 | NO-PROGRESS: overflow best 0.3563 vs 0.2186 before window: < 2 % in 6 h | REPORT-ONLY: lane-own kit (PLACE-S81-SVC decides;  |
| epyc9 | otc-897259-4883 | 897259 | s2close.queue | 72.9 | last meaningful line 72.8 h ago (66/66 lines) | NO-PROGRESS: no new non-iteration log line for 72.8 h | REPORT-ONLY: lane-own kit (ATTEND decides; never a |
| epyc14 | dpkit-kv3_hg_v1__r889141819-3456336 | kv3_hg_v1__r889141819 | 5_1_grt | 4.8 | grt rounds 2 overflow 5:42803 -> 10:9942 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3378078 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 4.9 | grt rounds 2 overflow 5:21947 -> 10:16615 | GRT-LABEL: DESIGN-FAIL: overflow 16615 at round 10 > 1000 |  |
| epyc8 | dpkit-ot_s81sl_leaf__t67-658907 | ot_s81sl_leaf__t67 | 5_1_grt | 0.8 | grt rounds 2 overflow 5:4795 -> 10:1118 | GRT-LABEL: DESIGN-FAIL: overflow 1118 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_hg_v1p5-910185 | kv3_hg_v1p5 | 5_2_route | 9.7 | last meaningful line 1.3 h ago (434/434 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pv_v7e-934318 | kv3_pv_v7e | 4_1_cts | 0.8 | last meaningful line 0.1 h ago (74/74 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | otc-1457325-6495 | 1457325 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | otc-1627247-24502 | 1627247 | combo.ff | 0.3 | last meaningful line 0.2 h ago (11576/11576 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1662899-27710 | 1662899 | combo.ff | 0.3 | last meaningful line 0.2 h ago (10996/10996 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1674938-16977 | 1674938 | combo.ff | 0.3 | last meaningful line 0.2 h ago (11763/11763 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1676966-21633 | 1676966 | combo.ff | 0.3 | last meaningful line 0.2 h ago (12242/12242 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc10 | otc-1886354-21641 | 1886354 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc10 | otc-2013828-29250 | 2013828 | 3_3_place_gp | 0.0 | last meaningful line 0.0 h ago (48/48 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-2064933-1012 | 2064933 | scan | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | otc-3891023-23013 | 3891023 | - | 1.7 |  | NO-DATA: no log found |  |
| epyc10 | otc-4094818-5891 | 4094818 | s2close.queue | 1.5 | last meaningful line 1.3 h ago (16/16 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | otc-432220-24847 | 432220 | fp | 1.1 | last meaningful line 0.1 h ago (900/900 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-434238-18713 | 434238 | fp | 1.1 | last meaningful line 0.1 h ago (905/905 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | otc-631856-13730 | 631856 | 4_1_cts | 1.0 | last meaningful line 0.5 h ago (49/49 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_hd_lep0N-633283 | s2eco-dp_hd_lep0N | - | 6.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl4ea58a5c__r84d0332e1-4094844 | s2eco-dp_kv3_pc_v1 | s2close.queue | 1.5 | last meaningful line 1.3 h ago (7/7 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r87bd89c1f-3992344 | s2eco-dp_kv3_pc_v1 | - | 6.9 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8c6505067-1817721 | s2eco-dp_kv3_pc_v1 | - | 5.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t28-3961179 | s2eco-dp_ot_s81sl_leaf__t28 | - | 1.6 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl706d9749-976741 | s2eco-dp_ot_s81sl_leaf__t54 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t62-4070889 | s2eco-dp_ot_s81sl_leaf__t62 | s2close.queue | 1.5 | last meaningful line 1.5 h ago (17/17 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t15_11 | tiles_chainSb_tiles_t15_11 | drt | 0.2 | last meaningful line 0.0 h ago (897/897 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t15_6 | tiles_chainSb_tiles_t15_6 | drt | 0.4 | last meaningful line 0.0 h ago (808/808 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t24_4 | tiles_chainSb_tiles_t24_4 | drt | 0.0 | last meaningful line 0.0 h ago (413/413 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | tiles_chainSb_tiles_t28_8 | tiles_chainSb_tiles_t28_8 | drt | 0.0 | last meaningful line 0.0 h ago (472/472 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | acl-95422 | acl | s2close.queue | 5.2 | last meaningful line 5.1 h ago (4/4 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t7-865171 | dsdv_slice_c1x_C__t7 | sdc_lint | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-3688798 | dsdv_slice_c1x_C__t9 | 1_2_yosys | 1.6 | last meaningful line 0.1 h ago (149/149 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-3705132 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.9 | last meaningful line 0.1 h ago (340/341 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | dpkit-hd_lep0N-1568103 | hd_lep0N | 6_report | 8.6 | last meaningful line 0.1 h ago (129/129 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-529054 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 5_1_grt | 4.7 | last meaningful line 2.0 h ago (2466/3475 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-3782907 | svc_hi_dsdv_svc_rs__t5_att | 3_5_place_dp | 5.8 | last meaningful line 0.0 h ago (186/186 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t6-529114 | svc_hi_dsdv_svc_rs__t6 | 4_1_cts | 4.7 | last meaningful line 0.0 h ago (10709/10709 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t5-645207 | svc_lo_dsdv_svc_rs__t5 | 3_3_place_gp | 4.6 | overflow best 0.1982 last 0.1982 rows 260 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t7-1387131 | svc_lo_dsdv_svc_rs__t7 | 3_3_place_gp | 3.8 | overflow best 0.2979 last 0.4903 rows 151 | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc13 | kvlane_hubc_dp | kvlane_hubc_dp | 3_5_place_dp | 0.9 | last meaningful line 0.4 h ago (167/167 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | otc-2501383-14562 | 2501383 | - | 12.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-347074-22651 | 347074 | winroute | 0.7 | last meaningful line 0.0 h ago (1135/1135 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-3513221-13207 | 3513221 | - | 1.8 |  | NO-DATA: no log found |  |
| epyc13 | otc-470828-30976 | 470828 | - | 0.6 |  | NO-DATA: no log found |  |
| epyc13 | otc-485059-32707 | 485059 | apply | 0.6 | last meaningful line 0.1 h ago (6/6 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | otc-641964-26645 | 641964 | apply | 0.4 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-817539-1209 | 817539 | winroute | 0.2 | last meaningful line 0.1 h ago (452/452 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-838375-9475 | 838375 | winroute | 0.2 | last meaningful line 0.0 h ago (465/465 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | otc-876216-22771 | 876216 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc13 | otc-943643-15347 | 943643 | reduce | 0.1 | last meaningful line 0.1 h ago (10/10 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_hroot-3876644 | s2eco-dp_kv3_hroot | route | 0.9 | last meaningful line 0.0 h ago (465/465 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_io_cor_v1-4044996 | s2eco-dp_kv3_io_cor_v1 | route | 0.7 | last meaningful line 0.5 h ago (217/217 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_kv3_pv_v6n-3452838 | s2eco-dp_kv3_pv_v6n | - | 6.6 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t25__cl431c660f-2286121 | s2eco-dp_ot_s81sl_leaf__t25 | - | 6.6 |  | NO-DATA: no log found |  |
| epyc13 | so_2300901_pg_23667 | so_2300901_pg_23667 | pg_check | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t20_12 | tiles_chainSb_tiles_t20_12 | drt | 0.1 | last meaningful line 0.0 h ago (664/664 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t20_20 | tiles_chainSb_tiles_t20_20 | drt | 0.3 | last meaningful line 0.0 h ago (419/419 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t28_19 | tiles_chainSb_tiles_t28_19 | drt | 0.0 | last meaningful line 0.0 h ago (578/578 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc13 | tiles_chainSb_tiles_t28_7 | tiles_chainSb_tiles_t28_7 | drt | 0.1 | last meaningful line 0.0 h ago (655/655 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-350786 | cbf_q00_s2 | 5_2_route | 3.3 | drt_violations best 129586 last 129586 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-cbn_q11__cl49ae4555-1645774 | cbn_q11 | 5_2_route | 33.2 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v2e-3531697 | kv3_pv_v2e | 5_2_route | 20.0 | drt_violations best 102380 last 102380 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_pv_v5ne-1528465 | kv3_pv_v5ne | 5_1_grt | 2.1 | last meaningful line 0.2 h ago (232/232 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc14 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-3434061 | ot_s81sl_leaf__t44 | abstract_exact | 4.9 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2823255 | sle_ctl | 4_1_cts | 0.4 | last meaningful line 0.0 h ago (73/73 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-sle_ctl__cla4f6f12f-2967873 | sle_ctl | 3_5_place_dp | 0.2 | last meaningful line 0.0 h ago (141/141 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-sle_hc2__cl9c4c4509__clf60c5152__pvcf529cc9-1075810 | sle_hc2 | postcts_gate_TT | 37.8 | last meaningful line 0.1 h ago (416/416 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | dpkit-sle_stm_v1__cl27746664-3172347 | sle_stm_v1 | generate_abstract | 35.8 | last meaningful line 0.2 h ago (49/49 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-slw_fe_v2__cle312294d-1886602 | slw_fe_v2 | 5_2_route | 7.7 | last meaningful line 0.2 h ago (293/294 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc14 | otc-1322067-25365 | 1322067 | route | 2.4 | last meaningful line 0.2 h ago (1331/1331 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc14 | otc-1324758-21021 | 1324758 | - | 2.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-1529656-20647 | 1529656 | run | 2.1 | last meaningful line 0.1 h ago (1456/1456 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc14 | otc-1535635-5767 | 1535635 | - | 2.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-2166285-6712 | 2166285 | 3_5_place_dp | 1.3 | last meaningful line 0.1 h ago (89/89 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2170129-12493 | 2170129 | signal | 1.3 | repair_Remaining best 31853 last 31853 rows 137 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-2171488-25550 | 2171488 | signal | 1.3 | repair_Remaining best 60628 last 60628 rows 106 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc14 | otc-2817834-5590 | 2817834 | pin | 0.4 | last meaningful line 0.2 h ago (50/50 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | otc-2842321-18454 | 2842321 | combo.ff | 0.4 | last meaningful line 0.2 h ago (11469/11469 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc14 | otc-285873-5975 | 285873 | 5_1_grt | 3.4 | last meaningful line 1.7 h ago (286/1303 lines) | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc14 | otc-288398-21618 | 288398 | - | 52.5 |  | NO-DATA: no log found |  |
| epyc14 | otc-2966061-2900 | 2966061 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.4659 last 0.6065 rows 23 | YOUNG: stage 0.2 h < 1 h |  |
| epyc14 | otc-2974178-20266 | 2974178 | run | 0.2 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2978779-27004 | 2978779 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2986885-27674 | 2986885 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc14 | otc-2988183-10915 | 2988183 | run | 0.2 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2989129-11467 | 2989129 | runG | 0.2 | last meaningful line 0.0 h ago (878/878 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2990869-28425 | 2990869 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2996099-8128 | 2996099 | grt | 0.2 | last meaningful line 0.0 h ago (177/177 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2996714-25686 | 2996714 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (539/539 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-3000519-30161 | 3000519 | winroute | 0.2 | last meaningful line 0.0 h ago (269/269 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3015904-30864 | 3015904 | route | 0.2 | last meaningful line 0.0 h ago (156/156 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3034684-5306 | 3034684 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | otc-334507-28716 | 334507 | trial | 3.4 | last meaningful line 0.5 h ago (1420/1421 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | otc-3499164-12349 | 3499164 | 5_2_route | 4.8 | drt_violations best 83503 last 83503 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc14 | otc-355355-4002 | 355355 | trial | 3.4 | last meaningful line 0.7 h ago (1421/1422 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_slw_hc2__cla3497502__cl16607c7a-2816173 | s2eco-dp_slw_hc2 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | so_2870158_pg_23645 | so_2870158_pg_23645 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_2997494_short_b587cf5c10 | so_2997494_short_b587cf5c10 | abstract_exact | 0.2 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v1-3880017 | kv3_pv_v1 | 5_2_route | 6.7 | last meaningful line 0.8 h ago (390/391 lines) | YOUNG: evidence 5.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v3n-3880647 | kv3_pv_v3n | 5_2_route | 6.7 | last meaningful line 0.5 h ago (398/399 lines) | YOUNG: evidence 5.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v5-1185192 | kv3_pv_v5 | 5_2_route | 5.6 | last meaningful line 0.5 h ago (396/397 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v6e-391156 | kv3_pv_v6e | 5_2_route | 6.2 | last meaningful line 0.5 h ago (382/383 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8-391333 | kv3_pv_v8 | 5_2_route | 6.2 | last meaningful line 0.3 h ago (379/380 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pv_v8e-1232221 | kv3_pv_v8e | 5_2_route | 5.6 | last meaningful line 0.3 h ago (375/376 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pve-1233061 | kv3_pve | 5_2_route | 5.6 | last meaningful line 0.5 h ago (367/368 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-757384 | svc_hi_dsdv_svc_rs__t3_rs | 5_2_route | 5.9 | last meaningful line 0.8 h ago (2491/2492 lines) | YOUNG: evidence 5.9 h < 7.5 h |  |
| epyc7 | dpkit-svc_lo_dsdv_svc_rs__t4-615383 | svc_lo_dsdv_svc_rs__t4 | 5_1_grt | 6.0 | last meaningful line 4.3 h ago (1451/2458 lines) | YOUNG: evidence 6.0 h < 7.5 h |  |
| epyc7 | otc-1156795-24667 | 1156795 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-1823469-4169 | 1823469 | session | 2.6 | last meaningful line 0.1 h ago (514/514 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-2471289-27039 | 2471289 | 5_1_grt | 4.9 | grt_hold_TNS best 1.20618e+06 last 1.20618e+06 rows 3 | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | otc-2482716-18522 | 2482716 | 5_1_grt | 4.9 | last meaningful line 1.3 h ago (327/1342 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc7 | otc-3104572-28483 | 3104572 | reduce | 0.0 | last meaningful line 0.0 h ago (9/9 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r817e6c402-1040171 | s2eco-dp_kv3_pc_v1 | - | 2.8 |  | NO-DATA: no log found |  |
| epyc7 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r825eb3cd0-1465584 | s2eco-dp_kv3_pc_v1 | - | 2.5 |  | NO-DATA: no log found |  |
| epyc7 | so_2533118_short_79c3cdf15b | so_2533118_short_79c3cdf15b | stage1_kvlane | 0.4 | last meaningful line 0.3 h ago (13/13 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | so_2888440_short_6d487af902 | so_2888440_short_6d487af902 | scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-cbf_q00_s2-2642922 | cbf_q00_s2 | 5_2_route | 2.2 | drt_violations best 134073 last 134073 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hg_v3-3240743 | kv3_hg_v3 | 3_1_place_gp_skip_io | 1.9 | overflow best 0.4876 last 0.573 rows 26 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t32-659425 | ot_s81sl_leaf__t32 | 5_1_grt | 0.8 | last meaningful line 0.2 h ago (317/1330 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc8 | dpkit-slw_su_c__cl19bb38ef-2854388 | slw_su_c | 5_2_route | 2.2 | last meaningful line 0.5 h ago (304/305 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-2447300-29319 | 2447300 | run | 2.4 | repair_TNS best 985456 last 985456 rows 1 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-2467822-30324 | 2467822 | run | 2.4 | repair_Remaining best 53961 last 53961 rows 158 | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-2495957-32410 | 2495957 | session | 0.2 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | otc-2511746-10025 | 2511746 | route | 2.4 | last meaningful line 0.2 h ago (425/425 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc8 | otc-2846957-16253 | 2846957 | s2close.queue | 2.2 | last meaningful line 2.0 h ago (70/70 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-3516549-28880 | 3516549 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc8 | otc-822961-18934 | 822961 | scan | 0.6 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_kv3_pc_v1__cl7f648944__r8898d69cf-2299527 | s2eco-dp_kv3_pc_v1 | s2close.queue | 2.5 | last meaningful line 2.3 h ago (5/5 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t51-3817413 | s2eco-dp_ot_s81sl_leaf__t51 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | tiles_chainSb_tiles_t14_14 | tiles_chainSb_tiles_t14_14 | drt | 0.4 | last meaningful line 0.0 h ago (932/932 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t20_16 | tiles_chainSb_tiles_t20_16 | drt | 0.3 | last meaningful line 0.1 h ago (532/532 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t24_12 | tiles_chainSb_tiles_t24_12 | drt | 0.0 | last meaningful line 0.0 h ago (600/600 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t24_13 | tiles_chainSb_tiles_t24_13 | drt | 0.1 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_chainSb_tiles_t25_14 | tiles_chainSb_tiles_t25_14 | drt | 0.0 | last meaningful line 0.0 h ago (652/652 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | v9_short_scan_lep0n | v9_short_scan_lep0n | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | acl-1624039 | acl | s2close.queue | 1.5 | last meaningful line 1.3 h ago (275/275 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc9 | ap-render-acl-1624039-2884777 | ap-render-acl-1624039 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-kit-2851217 | kit | abstract_exact | 16.7 | last meaningful line 1.0 h ago (7/7 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc9 | otc-132161-62 | 132161 | s2close.queue | 3.1 | last meaningful line 2.5 h ago (13/13 lines) | YOUNG: evidence 3.1 h < 7.5 h |  |
| epyc9 | otc-209242-24075 | 209242 | - | 3.0 |  | NO-DATA: no log found |  |
| epyc9 | otc-2150749-20432 | 2150749 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc9 | otc-2259993-14223 | 2259993 | abstract_exact | 0.8 | last meaningful line 0.8 h ago (7/7 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2291871-12329 | 2291871 | drc | 0.8 | last meaningful line 0.8 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc9 | otc-2633528-22229 | 2633528 | future.truth | 0.4 |  | NO-DATA: empty log |  |
| epyc9 | otc-2637441-4255 | 2637441 | stage2 | 4.0 | last meaningful line 3.5 h ago (6/6 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | otc-3004899-19044 | 3004899 | BC-trial.odb | 0.0 | last meaningful line 0.0 h ago (129/130 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepw_mus_LP__t2-3907869 | s2eco-dp_dsdv_slice_lepw_mus_LP__t2 | - | 5.8 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_hd_lep0N-55451 | s2eco-dp_hd_lep0N | - | 5.5 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t4-4133757 | s2eco-dp_ot_s81sl_kv_leaf__t4 | - | 3.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_kv_leaf__t5-3843571 | s2eco-dp_ot_s81sl_kv_leaf__t5 | - | 3.2 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-237709 | s2eco-dp_ot_s81sl_leaf__t12 | - | 5.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t12-3612500 | s2eco-dp_ot_s81sl_leaf__t12 | - | 6.3 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t3-2635440 | s2eco-dp_ot_s81sl_leaf__t3 | - | 12.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_slw_su_c__cl19bb38ef-2438870 | s2eco-dp_slw_su_c | - | 7.7 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-eng__t1-273917 | s2eco-eng__t1 | route | 2.8 | last meaningful line 0.2 h ago (407/407 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc9 | so_2896454_ff_33227 | so_2896454_ff_33227 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | so_2896454_tt_33227 | so_2896454_tt_33227 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | tiles_chainSb_tiles_t16_16 | tiles_chainSb_tiles_t16_16 | drt | 0.1 | last meaningful line 0.0 h ago (471/471 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t16_4 | tiles_chainSb_tiles_t16_4 | drt | 0.0 | last meaningful line 0.0 h ago (466/466 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t20_15 | tiles_chainSb_tiles_t20_15 | drt | 0.7 | last meaningful line 0.0 h ago (637/637 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t21_24 | tiles_chainSb_tiles_t21_24 | drt | 0.5 | last meaningful line 0.0 h ago (647/647 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t24_11 | tiles_chainSb_tiles_t24_11 | drt | 0.3 | last meaningful line 0.0 h ago (510/510 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_chainSb_tiles_t24_20 | tiles_chainSb_tiles_t24_20 | drt | 0.0 | last meaningful line 0.0 h ago (412/412 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | ap-render-dpkit-kv3_hg-3731039-2217503 | ap-render-dpkit-kv3_hg-3731039 | dump | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-1252015 | dsdv_slice_c3x_C__t1 | 1_1_yosys_canonicalize | 2.4 | last meaningful line 0.3 h ago (134/134 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_c3x_C__t1-897855 | dsdv_slice_c3x_C__t1 | 3_1_place_gp_skip_io | 2.4 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2817333 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 2.9 | last meaningful line 0.8 h ago (50/50 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-2870779 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 2.9 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| intel2 | dpkit-kit-2543774 | kit | 3_5_place_dp | 2.2 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-kv3_hg-3731039 | kv3_hg | abstract_exact | 23.0 | last meaningful line 1.5 h ago (5/5 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t69-903601 | ot_s81sl_leaf__t69 | 3_5_place_dp | 1.0 | last meaningful line 0.0 h ago (103/103 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-2570529 | ot_s81sl_leaf__t75 | 5_2_route | 2.9 | last meaningful line 0.3 h ago (318/319 lines) | YOUNG: evidence 2.9 h < 7.5 h |  |
| intel2 | dpkit-serdes__t3-3640977 | serdes__t3 | serdes_final_bind | 93.2 | last meaningful line 3.3 h ago (11/11 lines) | YOUNG: evidence 3.8 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-586384 | svc_hi_dsdv_svc_pvso_entry__t2 | 2_4_floorplan_pdn | 1.1 | last meaningful line 0.0 h ago (200/200 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t1-569349 | svc_hi_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9901 last 0.9901 rows 4 | YOUNG: stage 0.1 h < 1 h |  |
| intel2 | dpkit-svc_hi_dsdv_svc_rs__t5-604839 | svc_hi_dsdv_svc_rs__t5 | 3_3_place_gp | 1.1 | overflow best 0.6535 last 0.6535 rows 22 | YOUNG: stage 0.4 h < 1 h |  |
| intel2 | otc-1611094-29668 | 1611094 | ctsgrt | 0.6 | last meaningful line 0.1 h ago (58/58 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| intel2 | otc-1909660-29687 | 1909660 | - | 0.4 |  | NO-DATA: no log found |  |
| intel2 | otc-2068018-31134 | 2068018 | trial | 0.3 | last meaningful line 0.1 h ago (457/457 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| intel2 | otc-459615-16413 | 459615 | ctsgrt | 1.2 | last meaningful line 1.0 h ago (58/58 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| intel2 | so_2117114_pg_28308 | so_2117114_pg_28308 | - | 0.1 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-633778 | col_h10_r0_p1__t1 | 4_2_tapbal_grt | 24.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | otc-1664623-25120 | 1664623 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3317518-26438 | 3317518 | - | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-348606-664 | 348606 | winroute | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-356289-23782 | 356289 | - | 0.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3659769-6061 | 3659769 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | otc-3689759-31741 | 3689759 | - | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | prd-s2eco-col_h9_r2__t1__clce45cab5__pvfd79e8b6-3646958 | s2eco-col_h9_r2__t1 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-11b73b67-2986484 | 11b73b67 | 2_4_floorplan_pdn | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | otc-632298-29691 | 632298 | - | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2895827_short_ec61976245 | so_2895827_short_ec61976245 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2912006_short_5f366b1240 | so_2912006_short_5f366b1240 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | so_2913393_short_48eba73fc9 | so_2913393_short_48eba73fc9 | - | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f-2365265 | col_h10_r0_p1__t1 | 4_1_cts | 2.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2292230 | col_h9_r0_p3__t1 | 5_1_grt | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | otc-2033817-15478 | 2033817 | - | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | so_2677053_pg_89350 | so_2677053_pg_89350 | - | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p2__t1__cl9f71e63d__pva4376595-3799484 | s2eco-dp_col_h9_r0_p2__t1 | - | 2.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | prd-s2eco-dp_col_h9_r0_p5__t1__pvb22875c0-2476906 | s2eco-dp_col_h9_r0_p5__t1 | - | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-hd_lep0N-2500284 | hd_lep0N | 5_2_route | 51.5 | drt_violations best 83429 last 83429 rows 1 | before-window best 83429, window best 83429 | PROGRESS: drt_violations: active iteration at 38011 < best completed total 83429 (in-itera |  |
| epyc10 | dpkit-kv3_hgi_v5-915302 | kv3_hgi_v5 | 5_2_route | 9.7 | drt_violations best 46624 last 46624 rows 1 | before-window best 46624, window best 46624 | PROGRESS: drt_violations: active iteration at 25888 < best completed total 46624 (in-itera |  |
| epyc10 | dpkit-kv3_sys_c-651298 | kv3_sys_c | 3_3_place_gp | 1.0 | overflow best 0 last 0.6717 rows 13 | PROGRESS: overflow reached 0 |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t16-2583437 | s2eco-dp_ot_s81sl_leaf__t16 | s2close.queue | 23.0 | last meaningful line 6.8 h ago (5/5 lines) | PROGRESS: log still growing |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t24__cl81374cd8-2583160 | s2eco-dp_ot_s81sl_leaf__t24 | s2close.queue | 23.0 | last meaningful line 7.8 h ago (4/4 lines) | PROGRESS: computing (1.43 cores), quiet 7.82 h < 12 h: silence is not a stall while the CP |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-3290574 | kv3_pc_v1 | 5_2_route | 6.4 | drt_violations best 0 last 0 rows 6 | PROGRESS: drt_violations reached 0 |  |
| epyc14 | otc-2689442-27717 | 2689442 | STAGE1_ADVISORY | 11.9 | last meaningful line 3.7 h ago (12/12 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_pv_v1n-1236197 | kv3_pv_v1n | 4_1_cts | 19.4 | last meaningful line 0.5 h ago (120/120 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3-614223 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 6.0 | last meaningful line 5.5 h ago (1486/2493 lines) | PROGRESS: log still growing |  |
| epyc8 | otc-2962602-26483 | 2962602 | s2close.queue | 74.0 | last meaningful line 2.1 h ago (70/70 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t2-3993615 | svc_lo_dsdv_svc_rs__t2 | 3_3_place_gp | 50.9 | overflow best 0.3201 last 0.4645 rows 51 | before-window best 0.8745, window best 0.3201 | PROGRESS: overflow improved 63.4 % in window |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070440 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 23.0 | last meaningful line 7.8 h ago (4/4 lines) | PROGRESS: computing (4.25 cores), quiet 7.82 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t43-4070870 | s2eco-dp_ot_s81sl_leaf__t43 | s2close.queue | 23.0 | last meaningful line 7.8 h ago (4/4 lines) | PROGRESS: computing (6.65 cores), quiet 7.82 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t56-4070667 | s2eco-dp_ot_s81sl_leaf__t56 | s2close.queue | 23.0 | last meaningful line 7.8 h ago (4/4 lines) | PROGRESS: computing (4.65 cores), quiet 7.82 h < 12 h: silence is not a stall while the CP |  |
| intel2 | dpkit-kv3_hg_v1p3__r81da466fe-2385167 | kv3_hg_v1p3__r81da466fe | 5_2_route | 21.7 | drt_violations best 21 last 22 rows 32 | before-window best 115778, window best 21 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_hg_v1p3__r838481cd7-1844245 | kv3_hg_v1p3__r838481cd7 | 5_2_route | 22.0 | drt_violations best 40 last 40 rows 14 | before-window best 115365, window best 40 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_hg_v1p3__r8c662a835-2386059 | kv3_hg_v1p3__r8c662a835 | 5_2_route | 21.7 | drt_violations best 28 last 28 rows 7 | before-window best 112371, window best 28 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-kv3_hg_v1p6-1293762 | kv3_hg_v1p6 | 5_2_route | 22.2 | drt_violations best 12792 last 12792 rows 2 | before-window best 120741, window best 12792 | PROGRESS: drt_violations improved 89.4 % in window |  |
| intel2 | prd-s2eco-dp_ot_s81sl_leaf__t15-3758368 | s2eco-dp_ot_s81sl_leaf__t15 | s2close.queue | 23.0 | last meaningful line 5.3 h ago (8/8 lines) | PROGRESS: log still growing |  |
| epyc13 | dpkit-hd_lep0N-1931592 | hd_lep0N | 6_report | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | so_3373821_tt_56360 | so_3373821_tt_56360 | sta | 28.9 |  | PAUSED: container cgroup is frozen |  |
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
