# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 19:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 3, 'YOUNG': 85, 'NO-DATA': 25, 'KEEP': 48, 'PROGRESS': 12, 'PAUSED': 152}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-112317-12554 | 112317 | 5_1_grt | 9.4 | grt rounds 2 overflow 5:48278 -> 10:11467 | GRT-LABEL: DESIGN-FAIL: overflow 11467 at round 10 > 1000 |  |
| epyc9 | dpkit-hd_lep0N-1957132 | hd_lep0N | 5_1_grt | 3.6 | grt rounds 3 overflow 5:8273 -> 10:2563 -> 15:717 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-hd_lep0N-2415344 | hd_lep0N | 5_1_grt | 3.2 | grt rounds 2 overflow 5:18192 -> 10:5580 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-23294 | dsdv_slice_iq_C__t1 | 5_1_grt | 4.8 | last meaningful line 1.4 h ago (346/1351 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3897296 | ot_s81sl_leaf__t26 | 5_2_route | 5.0 | drt_violations best 4350 last 4350 rows 3 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2923764 | ot_s81sl_leaf__t53 | 5_2_route | 2.7 | last meaningful line 0.2 h ago (309/310 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-353435 | ot_s81sl_leaf__t8 | 5_1_grt | 1.5 | last meaningful line 0.2 h ago (328/1335 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1835137 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 11.8 | last meaningful line 0.7 h ago (1531/1533 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | otc-3786363-2425 | 3786363 | route | 5.0 | last meaningful line 0.1 h ago (437/437 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | otc-689966-2187 | 689966 | s2close.queue | 1.3 | last meaningful line 1.3 h ago (51/51 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl501e5681-1647906 | s2eco-dp_ot_s81sl_leaf__t54 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc10 | so_672912_pg_15318 | so_672912_pg_15318 | - | 0.8 |  | NO-DATA: no log found |  |
| epyc13 | acl-712309 | acl | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-2136352 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 11.2 | last meaningful line 3.5 h ago (1320/2330 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-419570 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.4 |  | NO-DATA: no log found |  |
| epyc13 | so_641198_ff_57357 | so_641198_ff_57357 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_641198_tt_57357 | so_641198_tt_57357 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | dpkit-cbf_q00_s2-42375 | cbf_q00_s2 | 3_3_place_gp | 1.4 | overflow best 0.1963 last 0.527 rows 136 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q01_s2-88920 | cbf_q01_s2 | 5_2_route | 8.2 | drt_violations best 54458 last 54458 rows 1 | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-1653667 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.4 | last meaningful line 2.5 h ago (335/1343 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v2__cle0015330-1301853 | kv3_hgi_v2 | 5_1_grt | 0.3 | last meaningful line 0.2 h ago (379/1386 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-sle_sc_v1__cl7479a5ec-196037 | sle_sc_v1 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl63e5a7a2-230582 | slw_sc_v1 | 3_3_place_gp | 1.2 | overflow best 0.3059 last 0.4702 rows 161 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-197549 | slw_sc_v1 | 3_3_place_gp | 1.2 | overflow best 0.3002 last 0.4788 rows 170 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v3-199092 | slw_sc_v3 | 3_3_place_gp | 1.2 | overflow best 0.2946 last 0.3389 rows 177 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t2_att-375474 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (40/40 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1399298-32286 | 1399298 | grt | 0.2 | last meaningful line 0.1 h ago (381/381 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1951534-17930 | 1951534 | route | 4.8 | last meaningful line 0.1 h ago (447/447 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc14 | so_1452008_pg_a41b4bf960 | so_1452008_pg_a41b4bf960 | pg_check | 0.1 | last meaningful line 0.1 h ago (17/17 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_1494681_ff_53065 | so_1494681_ff_53065 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | so_1494681_tt_53065 | so_1494681_tt_53065 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_tiles_plan | tiles_qc8r_tiles_plan | plan | 0.4 | last meaningful line 0.0 h ago (554/554 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-1984721 | bk_sel__t2 | 5_2_route | 1.6 | last meaningful line 0.1 h ago (339/340 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-2109265 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 4.0 | last meaningful line 1.3 h ago (335/1341 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hroot-3914040 | kv3_hroot | 5_2_route | 2.7 | drt_violations best 22353 last 22353 rows 1 | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-887497 | sle_ctl | 3_3_place_gp | 0.6 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 3_3_place_gp | 5.6 | overflow best 0.3023 last 0.4278 rows 662 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1983014 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 1.6 | last meaningful line 0.8 h ago (1309/1310 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-4037237 | svc_hi_dsdv_svc_rs__t2 | 3_4_place_resized | 1.0 | last meaningful line 0.0 h ago (43/43 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3598006 | svc_hi_dsdv_svc_rs__t2_att | 3_5_place_dp | 1.1 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-1558269 | tt_ctlm | 4_1_cts | 0.1 | last meaningful line 0.0 h ago (3696/3696 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-1340982-22910 | 1340982 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | otc-1341056-30034 | 1341056 | merged.clip | 0.3 |  | NO-DATA: empty log |  |
| epyc7 | otc-1457788-23923 | 1457788 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2581740-5097 | 2581740 | - | 3.7 |  | NO-DATA: no log found |  |
| epyc7 | place-s81-svc-qgrt-1365264 | place-s81-svc-qgrt | 3_5_place_dp | 0.3 | last meaningful line 0.0 h ago (51/51 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | place-s81-svc-qgrt-4191236 | place-s81-svc-qgrt | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_1613762_ff_73186 | so_1613762_ff_73186 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_1613762_tt_73186 | so_1613762_tt_73186 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | so_671406_ff_14603 | so_671406_ff_14603 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc7 | so_671406_tt_14603 | so_671406_tt_14603 | - | 0.7 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-3079074 | cbx_q10 | 5_1_grt | 0.2 | last meaningful line 0.0 h ago (201/201 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1780345 | dsdv_slice_lepw_mus_C__t1 | 1_2_yosys | 0.5 | last meaningful line 0.0 h ago (53/53 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-222474 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.1 | overflow best 0.7293 last 0.8331 rows 40 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-222650 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.1 | overflow best 0.7747 last 0.7897 rows 38 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2655192 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.6 | last meaningful line 0.1 h ago (111/111 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2680929 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.6 | overflow best 0.578 last 0.6932 rows 50 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2702892 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.6 | last meaningful line 0.1 h ago (100/100 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-3301478 | kv3_hgi_v5 | 3_3_place_gp | 1.5 | overflow best 0.1407 last 0.1407 rows 44 | YOUNG: stage 0.5 h < 1 h |  |
| epyc8 | dpkit-kv3_hgi_v6-3605179 | kv3_hgi_v6 | generate_abstract | 8.7 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | abstract_exact | 20.6 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t3-4118309 | ot_s81sl_kv_leaf__t3 | 5_2_route | 4.3 | drt_violations best 36439 last 36439 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-125946 | ot_s81sl_leaf__t17 | 5_2_route | 3.6 | last meaningful line 0.2 h ago (313/314 lines) | YOUNG: evidence 2.3 h < 7.5 h |  |
| epyc8 | dpkit-sle_sc_v3-3575564 | sle_sc_v3 | 3_3_place_gp | 1.4 | overflow best 0.0996 last 0.0996 rows 154 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_hc3__clccfc3e6b__pv39aac7a1-1294825 | slw_hc3 | abstract_exact | 6.2 | last meaningful line 0.1 h ago (9/9 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-3596883 | slw_sc_v1 | 3_3_place_gp | 1.4 | overflow best 0.3045 last 0.4136 rows 140 | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v2-3595834 | slw_sc_v2 | 3_4_place_resized | 1.4 | repair_Remaining best 46854 last 46854 rows 245 | YOUNG: stage 0.1 h < 1 h |  |
| epyc8 | dpkit-slw_stm_v1__cle34a73c3-3674378 | slw_stm_v1 | 3_3_place_gp | 1.3 | overflow best 0.2349 last 0.2349 rows 27 | YOUNG: stage 0.4 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-1931892 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.5 | overflow best 0.8102 last 0.8384 rows 21 | YOUNG: stage 0.3 h < 1 h |  |
| epyc8 | otc-1080818-7498 | 1080818 | route | 4.9 | last meaningful line 0.1 h ago (375/375 lines) | YOUNG: evidence 4.9 h < 7.5 h |  |
| epyc8 | otc-1713706-23609 | 1713706 | route | 2.0 | last meaningful line 0.2 h ago (354/354 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc8 | otc-3155293-20253 | 3155293 | 6_report | 1.5 | last meaningful line 0.3 h ago (146/146 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | so_2056309_pg_89482 | so_2056309_pg_89482 | generate_abstract | 0.0 | last meaningful line 0.0 h ago (72/72 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | so_3370744_pg_52155 | so_3370744_pg_52155 | abstract_exact | 1.1 | last meaningful line 0.6 h ago (7/7 lines) | YOUNG: evidence 1.1 h < 7.5 h |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 5_1_grt | 13.2 | last meaningful line 0.8 h ago (357/1363 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| epyc9 | dpkit-hd_ctl-1957333 | hd_ctl | 3_5_place_dp | 0.6 | last meaningful line 0.0 h ago (132/132 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_host_e-1925256 | hd_host_e | 4_1_cts | 0.6 | last meaningful line 0.0 h ago (2744/2744 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2574655 | hd_lep0N | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (74/74 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2575381 | hd_lep0N | 4_1_cts | 0.2 | last meaningful line 0.0 h ago (70/70 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_mesh-1992549 | hd_mesh | 3_3_place_gp | 0.6 | overflow best 0.4074 last 0.4074 rows 32 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-hd_spn_wshim_rx-2062762 | hd_spn_wshim_rx | 5_2_route | 0.5 | last meaningful line 0.0 h ago (127/127 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_st_n3_turn-2028942 | hd_st_n3_turn | 5_1_grt | 0.6 | last meaningful line 0.0 h ago (124/124 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-hd_tile-2611373 | hd_tile | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (2245/2246 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-109776 | ot_s81sl_leaf__t11 | generate_abstract | 4.8 | last meaningful line -0.0 h ago (65/65 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-596636 | ot_s81sl_leaf__t24 | 5_2_route | 4.5 | drt_violations best 34903 last 34903 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-372233 | ot_s81sl_leaf__t37 | 5_1_grt | 1.6 | last meaningful line 0.5 h ago (314/1325 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-375240 | ot_s81sl_leaf__t43 | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (5847/5847 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1022286 | ot_s81sl_leaf__t44 | 5_2_route | 4.2 | drt_violations best 51234 last 51234 rows 1 | YOUNG: evidence 3.0 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t68-4026918 | ot_s81sl_leaf__t68 | 5_2_route | 5.0 | drt_violations best 31773 last 31773 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t71-191849 | ot_s81sl_leaf__t71 | 5_2_route | 4.7 | drt_violations best 47109 last 47109 rows 1 | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2521303 | svc_hi_dsdv_svc_rs__t4_att | 2_1_floorplan | 0.2 | repair_Viol best 4037 last 4037 rows 1060 | YOUNG: stage 0.2 h < 1 h |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 11.7 | last meaningful line 0.7 h ago (153/153 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc9 | otc-2103433-24523 | 2103433 | part4 | 0.5 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | otc-2795734-9281 | 2795734 | part4 | 0.1 | last meaningful line 0.0 h ago (32/32 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 14.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_LP__t2-3207670 | s2eco-dp_dsdv_slice_lepe_mu_LP__t2 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_2933636_short_475c690a53 | so_2933636_short_475c690a53 | generate_abstract | 0.0 | last meaningful line -0.0 h ago (56/56 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | abstract_exact | 26.0 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.9 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | abstract_exact | 25.5 | last meaningful line 0.4 h ago (9/9 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 5_2_route | 23.6 | drt_violations best 89375 last 89375 rows 1 | YOUNG: evidence 3.9 h < 7.5 h |  |
| intel2 | so_2563699_ff_15228 | so_2563699_ff_15228 | abstract_exact | 1.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_2563699_tt_15228 | so_2563699_tt_15228 | abstract_exact | 1.2 | last meaningful line 0.2 h ago (9/9 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| intel2 | so_3083897_pg_96461 | so_3083897_pg_96461 | abstract_exact | 1.6 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | so_3531793_ff_60335 | so_3531793_ff_60335 | s2close.queue | 0.8 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_3531793_tt_60335 | so_3531793_tt_60335 | s2close.queue | 0.8 | last meaningful line 0.5 h ago (2/2 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_3824096_short_9dd5e3a5f1 | so_3824096_short_9dd5e3a5f1 | - | 0.2 |  | NO-DATA: no log found |  |
| intel2 | so_3953425_ff_30481 | so_3953425_ff_30481 | - | 0.6 |  | NO-DATA: no log found |  |
| intel2 | so_3953425_tt_30481 | so_3953425_tt_30481 | - | 0.6 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv74ebbc00-125856 | col_h10_r1__t1 | 5_2_route | 4.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-151279 | col_h10_r1__t1 | 5_2_route | 4.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv6398a5b7-3553879 | col_h9_r0_p6__t1 | 5_2_route | 5.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 5_2_route | 22.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-3009383 | col_h9_r0_p4__t1 | 5_2_route | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_1376995_short_24c27a955f | so_1376995_short_24c27a955f | - | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 5_2_route | 15.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1829485 | col_h9_r0_p2__t1 | 5_2_route | 13.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1667635 | col_h9_r0_p5__t1 | 5_2_route | 13.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1691024 | col_h9_r0_p5__t1 | 6_report | 13.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_2_route | 20.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 6_1_fill | 20.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 5_2_route | 16.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | abstract_exact | 24.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 5_2_route | 17.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 24.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | abstract_exact | 24.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | 6_report | 14.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 20.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | abstract_exact | 20.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 23.8 | last meaningful line 12.7 h ago (1475/2484 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 26.0 | last meaningful line 8.3 h ago (14715/14715 lines) | PROGRESS: computing (1.04 cores), quiet 8.25 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | dpkit-sle_fe_v2-1845098 | sle_fe_v2 | 3_3_place_gp | 11.6 | overflow best 0.2688 last 0.2688 rows 2230 | before-window best 0.2992, window best 0.2688 | PROGRESS: overflow improved 10.2 % in window |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_1_grt | 14.4 | last meaningful line 8.2 h ago (375/1446 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-38976 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 10.6 | last meaningful line 6.8 h ago (1331/2341 lines) | PROGRESS: computing (0.99 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc8 | dpkit-kv3_hgi_v7-3606987 | kv3_hgi_v7 | 5_2_route | 8.7 | drt_violations best 11 last 15 rows 46 | before-window best 53779, window best 11 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 16.2 | last meaningful line 6.0 h ago (13479/13479 lines) | PROGRESS: computing (0.95 cores), quiet 6.03 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 19.4 | last meaningful line 0.2 h ago (169/169 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 19.4 | last meaningful line 0.2 h ago (188/188 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 19.4 | last meaningful line 0.7 h ago (174/174 lines) | PROGRESS: log still growing |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 19.4 | last meaningful line 2.9 h ago (12655/12655 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_2_route | 26.0 | drt_violations best 92574 last 92574 rows 1 | before-window best 92574, window best 92574 | PROGRESS: drt_violations: active iteration at 52617 < best completed total 92574 (in-itera |  |
| epyc10 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t6-3473700-2102345 | ap-render-dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | ap-render-otc-689966-2187-2124397 | ap-render-otc-689966-2187 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-cbn_q11__cl49ae4555-345438 | cbn_q11 | 3_3_place_gp | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 5_1_grt | 4.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-141073 | col_h10_r1__t1 | 5_1_grt | 4.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3244645 | col_h9_r0_p2__t1 | 4_1_cts | 2.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-724187 | col_h9_r0_p3__t1 | 5_2_route | 6.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 5_1_grt | 5.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv7808008f-510518 | col_h9_r0_p6__t1 | 5_2_route | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8241ebb8-870500 | col_h9_r0_p6__t1 | 5_2_route | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv87853a7e-506568 | col_h9_r0_p6__t1 | 5_2_route | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8d617470-1315637 | col_h9_r0_p6__t1 | 4_1_cts | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv9da72aa7-891892 | col_h9_r0_p6__t1 | 5_2_route | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvb38a9d6c-1447765 | col_h9_r0_p6__t1 | 5_2_route | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvbdbd69f2-1164164 | col_h9_r0_p6__t1 | 5_2_route | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvde240d6d-1383190 | col_h9_r0_p6__t1 | 5_2_route | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvea45abf3-1400684 | col_h9_r0_p6__t1 | 5_2_route | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3579951 | col_h9_r1__t1 | 5_2_route | 5.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-3977003 | col_h9_r1__t1 | 5_2_route | 4.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-3898367 | col_h9_r2__t1 | 5_2_route | 5.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3914494 | col_h9_r2__t1 | 5_2_route | 5.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-coll_core-479540 | coll_core | 3_3_place_gp | 6.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-1827714 | kv3_hgi_v5 | 2_4_floorplan_pdn | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-1834037 | kv3_hgi_v5 | 2_4_floorplan_pdn | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-1868330 | kv3_hgi_v5 | 2_1_floorplan | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | s81disp-tap-t54-drt-449017 | s81disp-tap-t54-drt | - | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 12.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | acl-1475623 | acl | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 5_2_route | 15.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2935647 | col_h10_r0_p4__t1 | 5_1_grt | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h10_r2__t1__clac068e56-4074603 | col_h10_r2__t1 | 5_2_route | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-955024 | col_h9_r0_p2__t1 | 5_2_route | 13.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3716724 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r0_p6__t1__pv0012ba28-2348647 | col_h9_r0_p6__t1 | 5_2_route | 4.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-1280562 | col_h9_r1__t1 | abstract_exact | 12.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-1213952 | col_h9_r1__t1 | 5_2_route | 12.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-1344492 | col_h9_r1__t1 | 5_2_route | 12.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-1363410 | col_h9_r1__t1 | 5_2_route | 12.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 20.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1044319-1927 | 1044319 | gold_b.ys | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1110870-18294 | 1110870 | gold_b.ys | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1223021-23241 | 1223021 | gate_b.ys | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1226959-21895 | 1226959 | gold_b.ys | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2565159-31576 | 2565159 | - | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2813756-23961 | 2813756 | - | 3.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2965589-30528 | 2965589 | 4_1_cts | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3080510-26867 | 3080510 | deck_pin | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-327854-1083 | 327854 | gate_b.ys | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-343553-8468 | 343553 | lec | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-348933-13160 | 348933 | gold_b.ys | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-400782-4070 | 400782 | lec | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-4133100-16716 | 4133100 | gate_b.ys | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-626960-31090 | 626960 | gold_b.ys | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-647635-23789 | 647635 | lec | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-676209-29847 | 676209 | lec | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-679604-11554 | 679604 | gold_b.ys | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-726816-11964 | 726816 | lec | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-739410-10017 | 739410 | gate_b.ys | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-739655-11341 | 739655 | gate_b.ys | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-739782-19709 | 739782 | gold_b.ys | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-786325-11149 | 786325 | lec | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-822907-24728 | 822907 | gate_b.ys | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-823066-14982 | 823066 | gold_b.ys | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-867824-6226 | 867824 | bld | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-877535-8685 | 877535 | bld | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-895944-15363 | 895944 | gold_b.ys | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-964023-14038 | 964023 | gate_b.ys | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-965311-7627 | 965311 | lec | 0.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t30-561626 | s2eco-dp_ot_s81sl_leaf__t30 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | s81-serdes-parent-place-3660705 | s81-serdes-parent-place | 3_4_place_resized | 2.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 14.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 14.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2555357-603 | 2555357 | - | 3.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-kvt3-drt-1778591 | s81disp-tap-kvt3-drt | - | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t23-drt-1779429 | s81disp-tap-t23-drt | - | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t25-drt-1777213 | s81disp-tap-t25-drt | - | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t4-drt-1781858 | s81disp-tap-t4-drt | - | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t50-drt-1780060 | s81disp-tap-t50-drt | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t53-drt-1781115 | s81disp-tap-t53-drt | - | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t55-drt-1782139 | s81disp-tap-t55-drt | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t70-drt-1782621 | s81disp-tap-t70-drt | - | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | ap-ageom-kw-coll-core-dump-2304969 | coll-core-dump | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | ap-render-prd-s2eco-dp_sle_fe_v2-911853-1204177 | ap-render-prd-s2eco-dp_sle_fe_v2-911853 | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_2_route | 20.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1004731 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-1445715 | ot_s81sl_leaf__t66 | 3_3_place_gp | 3.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 4_1_cts | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | leaferr-pad-t44 | leaferr-pad-t44 | - | 8.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 11.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-606978-15239 | 606978 | lec | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-613225-24303 | 613225 | lec | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-614045-17671 | 614045 | lec | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-624789-6809 | 624789 | lec | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_io_cor_v1-1608428 | s2eco-dp_kv3_io_cor_v1 | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-911853 | s2eco-dp_sle_fe_v2 | - | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-slw_hc2__cla3497502__cl16607c7a-64522b00 | s2eco-slw_hc2 | - | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-tap-t1-drt-2797456 | s81disp-tap-t1-drt | - | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81disp-tap-t51-drt-2810857 | s81disp-tap-t51-drt | - | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2179513 | col_h10_r2__t1 | 4_1_cts | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1604367 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 3.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_2_route | 13.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-261091 | ot_s81sl_leaf__t32 | 3_3_place_gp | 4.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2333817 | ot_s81sl_leaf__t37 | 2_4_floorplan_pdn | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2334911 | ot_s81sl_leaf__t37 | 2_4_floorplan_pdn | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2395988 | ot_s81sl_leaf__t56 | 3_1_place_gp_skip_io | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | kqc-qfd_dv_s5_ctl_repair4_leaf_nopr-2408504 | qfd_dv_s5_ctl_repair4_leaf_nopr | 3_3_place_gp | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | kqc-qfd_dv_s5_ctl_repair4_leaf_nopr-2408504-lec | qfd_dv_s5_ctl_repair4_leaf_nopr | lec | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2345540-13828 | 2345540 | A | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-2876752-22442 | 2876752 | rel | 0.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-782644-26759 | 782644 | - | 1.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt4-drt-423023 | s81disp-tap-kvt4-drt | - | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt5-drt-413972 | s81disp-tap-kvt5-drt | - | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t10-drt-418699 | s81disp-tap-t10-drt | - | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t12-drt-421702 | s81disp-tap-t12-drt | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1534172 | col_h10_r1__t1 | 4_1_cts | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2505809 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-1499491 | col_h9_r0_p3__t1 | 3_5_place_dp | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 20.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 2_4_floorplan_pdn | 7.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1717573 | ot_s81sl_leaf__t1 | 3_3_place_gp | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t21-1603083 | ot_s81sl_leaf__t21 | 5_1_grt | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t33-3842494 | ot_s81sl_leaf__t33 | 3_3_place_gp | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t36-1652642 | ot_s81sl_leaf__t36 | 3_4_place_resized | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t45-3968293 | ot_s81sl_leaf__t45 | 5_2_route | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t62-1859054 | ot_s81sl_leaf__t62 | 3_3_place_gp | 5.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t7-1688230 | ot_s81sl_leaf__t7 | 3_3_place_gp | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-1965964 | ot_s81sl_leaf__t75 | 3_3_place_gp | 5.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-2235491 | ot_s81sl_leaf__t8 | 3_3_place_gp | 5.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | kvarea-coretx-eqr | kvarea-coretx-eqr | stat | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | kvarea-coretx-repro | kvarea-coretx-repro | stat | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | kvpc-clk-cl23f6a148 | kvpc-clk-cl23f6a148 | reroute | 1.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-pc_v3 | kvpc-clk-pc_v3 | reroute | 1.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-r877307f5d | kvpc-clk-r877307f5d | reroute | 1.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-r882954158 | kvpc-clk-r882954158 | reroute | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ot-rb-2659383-0-digest | ot-rb-2659383-0-digest | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | otc-2150534-6816 | 2150534 | 4_1_cts | 3.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-94934b6a | s2eco-ot_s81sl_leaf__t15-94934b6a | - | 2.3 |  | PAUSED: Docker reports the container paused |  |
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
