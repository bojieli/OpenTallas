# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 19:45 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 4, 'YOUNG': 110, 'NO-DATA': 15, 'KEEP': 50, 'PROGRESS': 7, 'PAUSED': 160}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc13 | otc-112317-12554 | 112317 | 5_1_grt | 9.9 | grt rounds 2 overflow 5:48278 -> 10:11467 | GRT-LABEL: DESIGN-FAIL: overflow 11467 at round 10 > 1000 |  |
| epyc9 | dpkit-hd_lep0N-1957132 | hd_lep0N | 5_1_grt | 4.1 | grt rounds 3 overflow 5:8273 -> 10:2563 -> 15:717 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-hd_lep0N-2415344 | hd_lep0N | 5_1_grt | 3.7 | grt rounds 2 overflow 5:18192 -> 10:5580 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-375240 | ot_s81sl_leaf__t43 | 5_1_grt | 2.1 | grt rounds 2 overflow 5:57268 -> 10:53387 | GRT-LABEL: DESIGN-FAIL: overflow 53387 at round 10 > 1000 |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-23294 | dsdv_slice_iq_C__t1 | 5_1_grt | 5.3 | last meaningful line 1.9 h ago (346/1352 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t26-3897296 | ot_s81sl_leaf__t26 | 6_report | 5.5 | last meaningful line 0.0 h ago (41/41 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2923764 | ot_s81sl_leaf__t53 | 5_2_route | 3.3 | drt_violations best 43318 last 43318 rows 1 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t8-353435 | ot_s81sl_leaf__t8 | 5_1_grt | 2.0 | last meaningful line 0.8 h ago (328/1341 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1835137 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 12.3 | last meaningful line 1.3 h ago (1531/2535 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc10 | otc-2971617-18055 | 2971617 | short-scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc10 | so_672912_short_7b871f8d53 | so_672912_short_7b871f8d53 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc10 | tiles_qc8r_tiles_t1_15 | tiles_qc8r_tiles_t1_15 | drt | 0.4 | last meaningful line 0.0 h ago (938/938 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t2_15 | tiles_qc8r_tiles_t2_15 | drt | 0.4 | last meaningful line 0.0 h ago (779/779 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t2_16 | tiles_qc8r_tiles_t2_16 | drt | 0.4 | last meaningful line 0.0 h ago (513/513 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t2_2 | tiles_qc8r_tiles_t2_2 | drt | 0.4 | last meaningful line 0.0 h ago (707/707 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t2_7 | tiles_qc8r_tiles_t2_7 | drt | 0.4 | last meaningful line 0.0 h ago (780/780 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-419570 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-sle_fw_v3-9f75e0d0 | s2eco-sle_fw_v3-9f75e0d0 | sqh_s2 | 0.1 | last meaningful line 0.1 h ago (14/14 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q00_s2-42375 | cbf_q00_s2 | 3_3_place_gp | 1.9 | overflow best 0.1963 last 0.3103 rows 202 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q01_s2-88920 | cbf_q01_s2 | 5_2_route | 8.7 | drt_violations best 54458 last 54458 rows 1 | YOUNG: evidence 3.3 h < 7.5 h |  |
| epyc14 | dpkit-dsdv_slice_lepw_mus_C__t1-1653667 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 5.9 | last meaningful line 3.0 h ago (335/1343 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc14 | dpkit-kv3_hgi_v2__cle0015330-1301853 | kv3_hgi_v2 | 5_1_grt | 0.8 | last meaningful line 0.7 h ago (379/1398 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl63e5a7a2-230582 | slw_sc_v1 | 3_3_place_gp | 1.7 | overflow best 0.2977 last 0.2996 rows 244 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-197549 | slw_sc_v1 | 3_3_place_gp | 1.7 | overflow best 0.3002 last 0.3025 rows 252 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v3-199092 | slw_sc_v3 | 3_3_place_gp | 1.7 | overflow best 0.2946 last 0.3464 rows 257 | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc14 | dpkit-svc_hi_dsdv_svc_rs__t2_att-375474 | svc_hi_dsdv_svc_rs__t2_att | 4_1_cts | 1.6 | last meaningful line 0.0 h ago (115/115 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | headfix_sdpieces | headfix_sdpieces | fast | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-1841739-21908 | 1841739 | short-scan | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-1883188-493 | 1883188 | ot_s81hd_ctl_nstrip | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1883189-25366 | 1883189 | grt | 0.1 | last meaningful line 0.1 h ago (436/436 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-1883196-18385 | 1883196 | grt | 0.1 | last meaningful line 0.1 h ago (436/436 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-2002946-4961 | 2002946 | apply | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t30-561626 | s2eco-dp_ot_s81sl_leaf__t30 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc14 | tiles_qc8r_tiles_plan | tiles_qc8r_tiles_plan | plan | 0.9 | last meaningful line 0.0 h ago (845/845 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-bk_sel__t2-1984721 | bk_sel__t2 | 5_2_route | 2.1 | last meaningful line 0.5 h ago (341/342 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-2109265 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 4.5 | last meaningful line 1.8 h ago (335/1342 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hroot-3914040 | kv3_hroot | 5_2_route | 3.2 | drt_violations best 22353 last 22353 rows 1 | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-887497 | sle_ctl | 3_3_place_gp | 1.1 | overflow best 0.2952 last 0.5608 rows 79 | YOUNG: stage 0.6 h < 1 h |  |
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 3_4_place_resized | 6.1 | repair_Remaining best 386177 last 386177 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1983014 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 2.1 | last meaningful line 0.3 h ago (1313/1314 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3598006 | svc_hi_dsdv_svc_rs__t2_att | 4_1_cts | 1.6 | last meaningful line 0.1 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-1558269 | tt_ctlm | 5_1_grt | 0.6 | last meaningful line 0.2 h ago (307/1318 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | otc-1340982-22910 | 1340982 | deck_pin | 0.8 | last meaningful line 0.7 h ago (1/1 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc7 | otc-1341056-30034 | 1341056 | macros_only.clip | 0.8 |  | NO-DATA: empty log |  |
| epyc7 | otc-2326815-20852 | 2326815 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-2486947-11675 | 2486947 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | otc-2581740-5097 | 2581740 | - | 4.2 |  | NO-DATA: no log found |  |
| epyc7 | place-s81-svc-qgrt-1365264 | place-s81-svc-qgrt | 4_1_cts | 0.7 | last meaningful line 0.1 h ago (121/121 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | place-s81-svc-qgrt-4191236 | place-s81-svc-qgrt | - | 1.4 |  | NO-DATA: no log found |  |
| epyc7 | tiles_qc8r_tiles_t1_16 | tiles_qc8r_tiles_t1_16 | drt | 0.4 | last meaningful line 0.0 h ago (451/451 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t1_17 | tiles_qc8r_tiles_t1_17 | drt | 0.4 | last meaningful line 0.0 h ago (513/513 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t2_13 | tiles_qc8r_tiles_t2_13 | drt | 0.4 | last meaningful line 0.0 h ago (988/988 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t2_14 | tiles_qc8r_tiles_t2_14 | drt | 0.4 | last meaningful line 0.0 h ago (707/707 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1780345 | dsdv_slice_lepw_mus_C__t1 | 1_2_yosys | 0.8 | last meaningful line 0.0 h ago (418/418 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-222474 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.3 | overflow best 0.5979 last 0.7125 rows 52 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-222650 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.3 | overflow best 0.5982 last 0.5982 rows 48 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2655192 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (150/150 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2680929 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 1.9 | overflow best 0.1989 last 0.1989 rows 77 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2702892 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 1.9 | last meaningful line 0.0 h ago (139/139 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-3301478 | kv3_hgi_v5 | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v6-3605179 | kv3_hgi_v6 | generate_abstract | 9.0 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | abstract_exact | 20.9 | last meaningful line 0.9 h ago (7/7 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t3-4118309 | ot_s81sl_kv_leaf__t3 | 5_2_route | 4.6 | drt_violations best 36439 last 36439 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-125946 | ot_s81sl_leaf__t17 | 5_2_route | 3.8 | last meaningful line 0.3 h ago (315/316 lines) | YOUNG: evidence 2.6 h < 7.5 h |  |
| epyc8 | dpkit-sle_sc_v3-3575564 | sle_sc_v3 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (82/82 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v1__cl64543eaf__cl4590432d-3596883 | slw_sc_v1 | 3_3_place_gp | 1.6 | overflow best 0.3045 last 0.3876 rows 182 | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | dpkit-slw_sc_v2-3595834 | slw_sc_v2 | 3_5_place_dp | 1.6 | last meaningful line 0.0 h ago (122/122 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | dpkit-slw_stm_v1__cle34a73c3-3674378 | slw_stm_v1 | 3_3_place_gp | 1.6 | overflow best 0.0997 last 0.0997 rows 43 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-1931892 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.7 | overflow best 0.4704 last 0.4704 rows 34 | YOUNG: stage 0.6 h < 1 h |  |
| epyc8 | otc-1080818-7498 | 1080818 | route | 5.1 | last meaningful line 0.1 h ago (420/420 lines) | YOUNG: evidence 5.1 h < 7.5 h |  |
| epyc8 | otc-1713706-23609 | 1713706 | route | 2.2 | last meaningful line 0.4 h ago (354/354 lines) | YOUNG: evidence 2.2 h < 7.5 h |  |
| epyc8 | otc-3155293-20253 | 3155293 | s2close.queue | 1.7 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| epyc8 | so_2056309_pg_89482 | so_2056309_pg_89482 | generate_abstract | 0.3 | last meaningful line 0.0 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_3370744_pg_52155 | so_3370744_pg_52155 | abstract_exact | 1.3 | last meaningful line 0.9 h ago (7/7 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t0_16 | tiles_qc8r_tiles_t0_16 | drt | 0.2 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t1_14 | tiles_qc8r_tiles_t1_14 | drt | 0.1 | last meaningful line 0.0 h ago (246/246 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t1_7 | tiles_qc8r_tiles_t1_7 | drt | 0.1 | last meaningful line 0.0 h ago (312/312 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t1_8 | tiles_qc8r_tiles_t1_8 | drt | 0.2 | last meaningful line 0.0 h ago (307/307 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t1_9 | tiles_qc8r_tiles_t1_9 | drt | 0.2 | last meaningful line 0.0 h ago (252/252 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t2_10 | tiles_qc8r_tiles_t2_10 | drt | 0.2 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t2_11 | tiles_qc8r_tiles_t2_11 | drt | 0.2 | last meaningful line 0.0 h ago (256/256 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t2_3 | tiles_qc8r_tiles_t2_3 | drt | 0.2 | last meaningful line 0.0 h ago (310/310 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t2_4 | tiles_qc8r_tiles_t2_4 | drt | 0.2 | last meaningful line 0.0 h ago (320/320 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t2_9 | tiles_qc8r_tiles_t2_9 | drt | 0.1 | last meaningful line 0.0 h ago (255/255 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2574655 | hd_lep0N | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (1144/1144 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2575381 | hd_lep0N | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (1258/1258 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t11-109776 | ot_s81sl_leaf__t11 | abstract_exact | 5.3 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-596636 | ot_s81sl_leaf__t24 | 5_2_route | 5.0 | drt_violations best 34903 last 34903 rows 1 | YOUNG: evidence 4.1 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-372233 | ot_s81sl_leaf__t37 | 5_1_grt | 2.1 | last meaningful line 1.0 h ago (314/1329 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1022286 | ot_s81sl_leaf__t44 | 5_2_route | 4.7 | drt_violations best 51234 last 51234 rows 1 | YOUNG: evidence 3.5 h < 7.5 h |  |
| epyc9 | dpkit-ot_s81sl_leaf__t71-191849 | ot_s81sl_leaf__t71 | 5_2_route | 5.2 | drt_violations best 47109 last 47109 rows 1 | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc9 | otc-2795734-9281 | 2795734 | part6 | 0.6 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 14.5 |  | NO-DATA: no log found |  |
| epyc9 | otc-3487052-7306 | 3487052 | part6 | 0.2 | last meaningful line 0.0 h ago (13/13 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_LP__t2-3207670 | s2eco-dp_dsdv_slice_lepe_mu_LP__t2 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc9 | so_2933636_short_475c690a53 | so_2933636_short_475c690a53 | abstract_exact | 0.5 | last meaningful line 0.3 h ago (5/5 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_13 | tiles_qc8r_tiles_t0_13 | drt | 0.0 | last meaningful line 0.0 h ago (250/250 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_14 | tiles_qc8r_tiles_t0_14 | drt | 0.1 | last meaningful line 0.0 h ago (305/305 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_17 | tiles_qc8r_tiles_t0_17 | drt | 0.4 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_18 | tiles_qc8r_tiles_t0_18 | drt | 0.4 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_19 | tiles_qc8r_tiles_t0_19 | drt | 0.4 | last meaningful line 0.0 h ago (316/316 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_20 | tiles_qc8r_tiles_t0_20 | drt | 0.1 | last meaningful line 0.0 h ago (325/325 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_10 | tiles_qc8r_tiles_t1_10 | drt | 0.4 | last meaningful line 0.0 h ago (750/750 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_13 | tiles_qc8r_tiles_t1_13 | drt | 0.4 | last meaningful line 0.0 h ago (634/634 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_18 | tiles_qc8r_tiles_t1_18 | drt | 0.4 | last meaningful line 0.0 h ago (313/313 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_19 | tiles_qc8r_tiles_t1_19 | drt | 0.4 | last meaningful line 0.0 h ago (378/378 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_20 | tiles_qc8r_tiles_t1_20 | drt | 0.4 | last meaningful line 0.0 h ago (558/558 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_21 | tiles_qc8r_tiles_t1_21 | drt | 0.4 | last meaningful line 0.0 h ago (663/663 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_22 | tiles_qc8r_tiles_t1_22 | drt | 0.4 | last meaningful line 0.0 h ago (511/511 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_3 | tiles_qc8r_tiles_t1_3 | drt | 0.0 | last meaningful line 0.0 h ago (425/425 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_0 | tiles_qc8r_tiles_t2_0 | drt | 0.1 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_1 | tiles_qc8r_tiles_t2_1 | drt | 0.1 | last meaningful line 0.0 h ago (254/254 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_12 | tiles_qc8r_tiles_t2_12 | drt | 0.4 | last meaningful line 0.0 h ago (452/452 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_6 | tiles_qc8r_tiles_t2_6 | drt | 0.1 | last meaningful line 0.0 h ago (314/314 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_8 | tiles_qc8r_tiles_t2_8 | drt | 0.4 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | abstract_exact | 26.5 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | abstract_exact | 26.0 | last meaningful line 0.8 h ago (9/9 lines) | YOUNG: evidence 2.0 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 5_2_route | 24.1 | drt_violations best 89375 last 89375 rows 1 | YOUNG: evidence 4.4 h < 7.5 h |  |
| intel2 | kvarea-coretx-saface | kvarea-coretx-saface | sa_face.outer | 0.1 | last meaningful line 0.1 h ago (5/5 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| intel2 | so_2311315_short_88b5ba4cec | so_2311315_short_88b5ba4cec | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_2563699_ff_15228 | so_2563699_ff_15228 | abstract_exact | 1.7 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | so_2563699_tt_15228 | so_2563699_tt_15228 | abstract_exact | 1.7 | last meaningful line 0.6 h ago (9/9 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| intel2 | so_2659383_short_1bb207089a | so_2659383_short_1bb207089a | - | 0.5 |  | NO-DATA: no log found |  |
| intel2 | so_3083897_pg_96461 | so_3083897_pg_96461 | abstract_exact | 2.1 | last meaningful line 1.1 h ago (9/9 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv74ebbc00-125856 | col_h10_r1__t1 | 5_2_route | 5.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-151279 | col_h10_r1__t1 | 5_2_route | 5.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-724187 | col_h9_r0_p3__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv6398a5b7-3553879 | col_h9_r0_p6__t1 | 5_2_route | 5.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv9da72aa7-891892 | col_h9_r0_p6__t1 | 5_2_route | 1.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 5_2_route | 22.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__clac068e56-4074603 | col_h10_r2__t1 | 5_2_route | 2.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-955024 | col_h9_r0_p2__t1 | 5_2_route | 13.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-3009383 | col_h9_r0_p4__t1 | 5_2_route | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_1884367_ff_12158 | so_1884367_ff_12158 | stage1 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 5_2_route | 15.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1829485 | col_h9_r0_p2__t1 | 5_2_route | 14.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1667635 | col_h9_r0_p5__t1 | 5_2_route | 14.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pveda1ecc9-1691024 | col_h9_r0_p5__t1 | abstract_exact | 14.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 6_report | 21.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 5_2_route | 16.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | abstract_exact | 25.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 5_2_route | 18.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | generate_abstract | 24.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | abstract_exact | 24.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | abstract_exact | 14.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 21.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 24.3 | last meaningful line 13.3 h ago (1475/2484 lines) | PROGRESS: computing (1 cores) inside the bounded GRT extra-iteration loop, which prints no |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 26.5 | last meaningful line 8.8 h ago (14715/14715 lines) | PROGRESS: computing (1.04 cores), quiet 8.75 h < 12 h: silence is not a stall while the CP |  |
| epyc14 | dpkit-sle_fe_v2-1845098 | sle_fe_v2 | 3_3_place_gp | 12.1 | overflow best 0.2682 last 0.3729 rows 2321 | before-window best 0.2992, window best 0.2682 | PROGRESS: overflow improved 10.4 % in window |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_1_grt | 14.9 | last meaningful line 8.7 h ago (375/1448 lines) | PROGRESS: GRT extra iterations in flight, overflow falling or within the residual allowanc |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-3079074 | cbx_q10 | 5_1_grt | 0.5 | grt_overflow best 0 last 0 rows 1 | PROGRESS: grt_overflow reached 0 |  |
| epyc8 | dpkit-kv3_hgi_v7-3606987 | kv3_hgi_v7 | 5_2_route | 9.0 | drt_violations best 11 last 14 rows 49 | before-window best 53779, window best 11 | PROGRESS: drt_violations improved 100.0 % in window |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_2_route | 26.5 | drt_violations best 92574 last 92574 rows 1 | before-window best 92574, window best 92574 | PROGRESS: drt_violations: active iteration at 47006 < best completed total 92574 (in-itera |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 5_1_grt | 5.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-141073 | col_h10_r1__t1 | 5_1_grt | 5.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3244645 | col_h9_r0_p2__t1 | 4_1_cts | 2.8 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 5_1_grt | 5.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv7808008f-510518 | col_h9_r0_p6__t1 | 5_2_route | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8241ebb8-870500 | col_h9_r0_p6__t1 | 5_2_route | 1.6 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv87853a7e-506568 | col_h9_r0_p6__t1 | 5_2_route | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8d617470-1315637 | col_h9_r0_p6__t1 | 4_2_tapbal_grt | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvb38a9d6c-1447765 | col_h9_r0_p6__t1 | 5_2_route | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvbdbd69f2-1164164 | col_h9_r0_p6__t1 | 5_2_route | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvde240d6d-1383190 | col_h9_r0_p6__t1 | 5_2_route | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvea45abf3-1400684 | col_h9_r0_p6__t1 | 5_2_route | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3579951 | col_h9_r1__t1 | 5_2_route | 5.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-3977003 | col_h9_r1__t1 | 5_2_route | 5.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-3898367 | col_h9_r2__t1 | 5_2_route | 5.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3914494 | col_h9_r2__t1 | 5_2_route | 5.5 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-coll_core-479540 | coll_core | 3_4_place_resized | 7.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-1827714 | kv3_hgi_v5 | 3_1_place_gp_skip_io | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-1834037 | kv3_hgi_v5 | 2_4_floorplan_pdn | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-1868330 | kv3_hgi_v5 | 2_4_floorplan_pdn | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-689966-2187 | 689966 | s2close.queue | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl501e5681-1647906 | s2eco-dp_ot_s81sl_leaf__t54 | - | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | s81disp-tap-t54-drt-449017 | s81disp-tap-t54-drt | - | 1.6 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 13.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 5_2_route | 16.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-2935647 | col_h10_r0_p4__t1 | 5_2_route | 3.7 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3716724 | col_h9_r0_p5__t1 | 4_2_tapbal_grt | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r0_p6__t1__pv0012ba28-2348647 | col_h9_r0_p6__t1 | 5_2_route | 4.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-1213952 | col_h9_r1__t1 | 5_2_route | 13.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-1344492 | col_h9_r1__t1 | 5_2_route | 12.8 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-1363410 | col_h9_r1__t1 | 5_2_route | 12.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 21.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1044319-1927 | 1044319 | gold_b.ys | 1.1 |  | PAUSED: container cgroup is frozen |  |
| epyc14 | otc-1110870-18294 | 1110870 | gold_b.ys | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1226959-21895 | 1226959 | gold_b.ys | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1623229-4129 | 1623229 | gold_b.ys | 0.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1782810-10763 | 1782810 | - | 0.3 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1890162-8934 | 1890162 | gate_b.ys | 0.1 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2565159-31576 | 2565159 | - | 4.2 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2813756-23961 | 2813756 | - | 3.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-2965589-30528 | 2965589 | 4_1_cts | 3.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-3080510-26867 | 3080510 | shorts | 3.4 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-327854-1083 | 327854 | gate_b.ys | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-343553-8468 | 343553 | lec | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-348933-13160 | 348933 | gold_b.ys | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-400782-4070 | 400782 | lec | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-4133100-16716 | 4133100 | gate_b.ys | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-626960-31090 | 626960 | gold_b.ys | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-647635-23789 | 647635 | lec | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-676209-29847 | 676209 | lec | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-679604-11554 | 679604 | gold_b.ys | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-726816-11964 | 726816 | lec | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-739410-10017 | 739410 | gate_b.ys | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-739655-11341 | 739655 | gate_b.ys | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-739782-19709 | 739782 | gold_b.ys | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-786325-11149 | 786325 | lec | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-823066-14982 | 823066 | gold_b.ys | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-867824-6226 | 867824 | bld | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-877535-8685 | 877535 | bld | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-895944-15363 | 895944 | gold_b.ys | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-964023-14038 | 964023 | gate_b.ys | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 15.1 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 14.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-kvt3-drt-1778591 | s81disp-tap-kvt3-drt | - | 1.8 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t23-drt-1779429 | s81disp-tap-t23-drt | - | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t25-drt-1777213 | s81disp-tap-t25-drt | - | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t4-drt-1781858 | s81disp-tap-t4-drt | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t50-drt-1780060 | s81disp-tap-t50-drt | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t53-drt-1781115 | s81disp-tap-t53-drt | - | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t55-drt-1782139 | s81disp-tap-t55-drt | - | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t70-drt-1782621 | s81disp-tap-t70-drt | - | 1.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | ap-render-prd-s2eco-dp_sle_fe_v2-911853-1204177 | ap-render-prd-s2eco-dp_sle_fe_v2-911853 | - | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_2_route | 21.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1004731 | kv3_pc_v1 | 3_1_place_gp_skip_io | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-1445715 | ot_s81sl_leaf__t66 | 3_4_place_resized | 3.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 4_1_cts | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | leaferr-pad-t44 | leaferr-pad-t44 | - | 8.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 11.9 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-606978-15239 | 606978 | lec | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-613225-24303 | 613225 | lec | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-614045-17671 | 614045 | lec | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-624789-6809 | 624789 | lec | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_io_cor_v1-1608428 | s2eco-dp_kv3_io_cor_v1 | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-911853 | s2eco-dp_sle_fe_v2 | - | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-slw_hc2__cla3497502__cl16607c7a-64522b00 | s2eco-slw_hc2 | - | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81disp-tap-t1-drt-2797456 | s81disp-tap-t1-drt | - | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81disp-tap-t51-drt-2810857 | s81disp-tap-t51-drt | - | 1.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2179513 | col_h10_r2__t1 | 4_1_cts | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1604367 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 4.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_2_route | 13.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 5_1_grt | 13.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_ctl-1957333 | hd_ctl | 4_1_cts | 1.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-hd_host_e-1925256 | hd_host_e | 5_1_grt | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_mesh-1992549 | hd_mesh | 4_1_cts | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_spn_wshim_rx-2062762 | hd_spn_wshim_rx | 5_2_route | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_st_n3_turn-2028942 | hd_st_n3_turn | 5_2_route | 1.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_tile-2611373 | hd_tile | 4_1_cts | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-261091 | ot_s81sl_leaf__t32 | 3_3_place_gp | 5.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2333817 | ot_s81sl_leaf__t37 | 3_3_place_gp | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2334911 | ot_s81sl_leaf__t37 | 3_2_place_iop | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2395988 | ot_s81sl_leaf__t56 | 3_1_place_gp_skip_io | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t68-4026918 | ot_s81sl_leaf__t68 | 5_2_route | 5.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2521303 | svc_hi_dsdv_svc_rs__t4_att | 2_4_floorplan_pdn | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 16.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 12.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 19.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | kqc-qfd_dv_s5_ctl_repair4_leaf_nopr-2408504 | qfd_dv_s5_ctl_repair4_leaf_nopr | 3_3_place_gp | 0.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | kqc-qfd_dv_s5_ctl_repair4_leaf_nopr-2408504-lec | qfd_dv_s5_ctl_repair4_leaf_nopr | lec | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2345540-13828 | 2345540 | A | 0.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-2876752-22442 | 2876752 | rel | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-3042879-12296 | 3042879 | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-782644-26759 | 782644 | - | 1.9 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt4-drt-423023 | s81disp-tap-kvt4-drt | - | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt5-drt-413972 | s81disp-tap-kvt5-drt | - | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t10-drt-418699 | s81disp-tap-t10-drt | - | 1.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t12-drt-421702 | s81disp-tap-t12-drt | - | 1.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1534172 | col_h10_r1__t1 | 4_2_tapbal_grt | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-1054641 | col_h9_r0_p2__t1 | 3_1_place_gp_skip_io | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2505809 | col_h9_r0_p2__t1 | 3_4_place_resized | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-1759267 | col_h9_r0_p3__t1 | port_bind | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 21.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 2_4_floorplan_pdn | 8.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1717573 | ot_s81sl_leaf__t1 | 3_5_place_dp | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t21-1603083 | ot_s81sl_leaf__t21 | 5_1_grt | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t33-3842494 | ot_s81sl_leaf__t33 | 3_3_place_gp | 3.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t36-1652642 | ot_s81sl_leaf__t36 | 5_1_grt | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t45-3968293 | ot_s81sl_leaf__t45 | 5_2_route | 3.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t62-1859054 | ot_s81sl_leaf__t62 | 3_5_place_dp | 5.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t7-1688230 | ot_s81sl_leaf__t7 | 4_1_cts | 2.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-1965964 | ot_s81sl_leaf__t75 | 3_3_place_gp | 5.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-2235491 | ot_s81sl_leaf__t8 | 3_3_place_gp | 5.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | kvarea-coretx-r2 | kvarea-coretx-r2 | sa_face.outer | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | kvpc-clk-cl23f6a148 | kvpc-clk-cl23f6a148 | reroute | 1.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-pc_v3 | kvpc-clk-pc_v3 | reroute | 1.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-r877307f5d | kvpc-clk-r877307f5d | reroute | 1.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-r882954158 | kvpc-clk-r882954158 | reroute | 1.0 |  | PAUSED: Docker reports the container paused |  |
| intel2 | ot-rb-3531793-0-digest | ot-rb-3531793-0-digest | - | 0.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | ot-rb-3953425-0-digest | ot-rb-3953425-0-digest | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-1394619-29220 | 1394619 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-1394620-31949 | 1394620 | - | 0.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2150534-6816 | 2150534 | 4_1_cts | 3.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-94934b6a | s2eco-ot_s81sl_leaf__t15-94934b6a | - | 2.8 |  | PAUSED: Docker reports the container paused |  |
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
