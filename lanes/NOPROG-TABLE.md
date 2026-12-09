# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 21:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'UNSIGNABLE': 2, 'GRT-LABEL': 1, 'YOUNG': 103, 'NO-DATA': 18, 'KEEP': 51, 'PROGRESS': 8, 'PAUSED': 137}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-slw_su_c__cl92142dac-3864439 | slw_su_c | 3_3_place_gp | 7.6 | last meaningful line 0.0 h ago (212/212 lines) | UNSIGNABLE: 4_1_cts.json latest setup WNS -3136.06 ps (< -300, gate TT >= -42); job age 7.6  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| intel2 | otc-2150534-6816 | 2150534 | 4_1_cts | 5.2 | repair_Violations best 0 last 0 rows 1 | UNSIGNABLE: 4_1_cts.json latest setup WNS -1905.38 ps (< -300, gate TT >= -42); job age 5.2  | UNSIGNABLE (hub: ot-run --cancel --reason design o |
| epyc9 | dpkit-hd_lep0N-2415344 | hd_lep0N | 5_1_grt | 5.2 | grt rounds 3 overflow 5:18192 -> 10:5580 -> 15:1253 | GRT-LABEL: DESIGN-FAIL: GRT-0273 (clock NDR dropped under congestion) |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-23294 | dsdv_slice_iq_C__t1 | 5_1_grt | 6.8 | last meaningful line 3.4 h ago (346/1355 lines) | YOUNG: evidence 3.7 h < 7.5 h |  |
| epyc10 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2923764 | ot_s81sl_leaf__t53 | 5_2_route | 4.8 | drt_violations best 43318 last 43318 rows 1 | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-1835137 | svc_hi_dsdv_svc_pvso_entry__t1 | 5_1_grt | 13.8 | last meaningful line 2.8 h ago (1531/2537 lines) | YOUNG: evidence 3.6 h < 7.5 h |  |
| epyc10 | so_672912_pg_15318 | so_672912_pg_15318 | - | 1.2 |  | NO-DATA: no log found |  |
| epyc10 | tiles_qc8r_tiles_t2_1 | tiles_qc8r_tiles_t2_1 | drt | 0.5 | last meaningful line 0.0 h ago (1053/1053 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t2_12 | tiles_qc8r_tiles_t2_12 | drt | 0.5 | last meaningful line 0.0 h ago (926/926 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t2_13 | tiles_qc8r_tiles_t2_13 | drt | 0.5 | last meaningful line 0.0 h ago (774/774 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t2_14 | tiles_qc8r_tiles_t2_14 | drt | 0.5 | last meaningful line 0.0 h ago (1039/1039 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc10 | tiles_qc8r_tiles_t2_15 | tiles_qc8r_tiles_t2_15 | drt | 0.5 | last meaningful line 0.1 h ago (827/827 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc13 | prd-s2eco-dp_ot_s81sl_leaf__t65-2245851 | s2eco-dp_ot_s81sl_leaf__t65 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | so_1980506_pg_65817 | so_1980506_pg_65817 | pg_check | 0.0 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | dpkit-cbf_q01_s2-2908717 | cbf_q01_s2 | 5_2_route | 0.3 | last meaningful line 0.1 h ago (352/353 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | dpkit-slw_sc_v1__cl63e5a7a2-3031461 | slw_sc_v1 | 3_3_place_gp | 0.1 | overflow best 0.338 last 0.338 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-slw_sc_v1__cl64543eaf__cl5e017c6f-3031691 | slw_sc_v1 | 3_3_place_gp | 0.1 | overflow best 0.3377 last 0.3377 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | dpkit-slw_sc_v3-3032776 | slw_sc_v3 | 3_3_place_gp | 0.1 | overflow best 0.3586 last 0.3586 rows 1 | YOUNG: stage 0.1 h < 1 h |  |
| epyc14 | otc-2911186-1358 | 2911186 | gate_b.ys | 0.3 | last meaningful line 0.2 h ago (202991/202991 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-2914323-24808 | 2914323 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | otc-2979878-18845 | 2979878 | gold_b.ys | 0.2 | last meaningful line 0.0 h ago (98292/98292 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc14 | otc-3017514-25758 | 3017514 | gold_b.ys | 0.2 | last meaningful line 0.0 h ago (103573/103573 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | otc-626960-31090 | 626960 | gold_b.ys | 2.9 | last meaningful line 1.0 h ago (88474/88474 lines) | YOUNG: evidence 2.8 h < 7.5 h |  |
| epyc14 | otc-679604-11554 | 679604 | gold_b.ys | 2.8 | last meaningful line 1.0 h ago (98461/98461 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | otc-726816-11964 | 726816 | lec | 2.8 | LEC last write 0.1 h ago | YOUNG: evidence 2.8 h < 6 h |  |
| epyc14 | otc-739655-11341 | 739655 | gate_b.ys | 2.8 | last meaningful line 1.0 h ago (173344/173344 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc14 | prd-s2eco-dp_ot_s81sl_leaf__t30-2906527 | s2eco-dp_ot_s81sl_leaf__t30 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc14 | so_2908090_ff_81144 | so_2908090_ff_81144 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_2908090_tt_81144 | so_2908090_tt_81144 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_2921174_short_ee5fcdc009 | so_2921174_short_ee5fcdc009 | scan | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_2935537_ff_42931 | so_2935537_ff_42931 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | so_2935537_tt_42931 | so_2935537_tt_42931 | s2close.queue | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc14 | tiles_chain3_tiles_plan | tiles_chain3_tiles_plan | plan | 0.8 | last meaningful line 0.0 h ago (349/349 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| epyc14 | tiles_headcnt_fix_t7_16 | tiles_headcnt_fix_t7_16 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_headcnt_fix_t7_3 | tiles_headcnt_fix_t7_3 | fix | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_fix_t12_39 | tiles_qc8r_fix_t12_39 | fix | 0.0 | last meaningful line 0.0 h ago (5/5 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | tiles_qc8r_tiles_plan | tiles_qc8r_tiles_plan | plan | 2.4 | last meaningful line -0.0 h ago (1788/1788 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_mu_C__t1-2109265 | dsdv_slice_lepe_mu_C__t1 | 5_1_grt | 6.0 | last meaningful line 3.3 h ago (335/1344 lines) | YOUNG: evidence 4.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hroot-3914040 | kv3_hroot | abstract_exact | 4.7 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 4.7 h < 7.5 h |  |
| epyc7 | dpkit-sle_ctl__cla4f6f12f-887497 | sle_ctl | 3_3_place_gp | 2.6 | overflow best 0.2276 last 0.5367 rows 529 | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-tt_ctlm-1558269 | tt_ctlm | 5_2_route | 2.1 | drt_violations best 48804 last 48804 rows 1 | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l0_we96f11-3711157-lec | qfd_qc_su_lane_w_l0_we96f11 | lec | 0.4 | LEC last write 0.0 h ago | YOUNG: evidence 0.4 h < 6 h |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l1_w0e61bf-3710928 | qfd_qc_su_lane_w_l1_w0e61bf | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (301/301 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l1_w0e61bf-3710928-lec | qfd_qc_su_lane_w_l1_w0e61bf | lec | 0.4 | LEC last write 0.0 h ago | YOUNG: evidence 0.4 h < 6 h |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l2_w3e1dda-3711824-lec | qfd_qc_su_lane_w_l2_w3e1dda | lec | 0.4 | LEC last write 0.0 h ago | YOUNG: evidence 0.4 h < 6 h |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l3_w3a64f4-3712478 | qfd_qc_su_lane_w_l3_w3a64f4 | 3_4_place_resized | 0.7 | last meaningful line 0.0 h ago (28/28 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l3_w3a64f4-3712478-lec | qfd_qc_su_lane_w_l3_w3a64f4 | lec | 0.4 | LEC last write 0.0 h ago | YOUNG: evidence 0.4 h < 6 h |  |
| epyc7 | otc-440383-28408 | 440383 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-440394-29788 | 440394 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-440398-26016 | 440398 | ot_s81hd_ctl | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | otc-584593-11050 | 584593 | route | 0.1 | last meaningful line 0.0 h ago (271/271 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | place-s81-svc-qgrt-4191236 | place-s81-svc-qgrt | - | 2.9 |  | NO-DATA: no log found |  |
| epyc7 | so_4165263_pg_17610 | so_4165263_pg_17610 | abstract_exact | 0.1 | last meaningful line 0.1 h ago (7/7 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t1_38 | tiles_qc8r_tiles_t1_38 | drt | 0.0 | last meaningful line -0.0 h ago (248/248 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t1_9 | tiles_qc8r_tiles_t1_9 | drt | 0.5 | last meaningful line 0.0 h ago (640/640 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t2_10 | tiles_qc8r_tiles_t2_10 | drt | 0.5 | last meaningful line 0.0 h ago (1051/1051 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc7 | tiles_qc8r_tiles_t2_11 | tiles_qc8r_tiles_t2_11 | drt | 0.5 | last meaningful line 0.0 h ago (917/917 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-1780345 | dsdv_slice_lepw_mus_C__t1 | 3_3_place_gp | 2.5 | overflow best 0.5924 last 0.5924 rows 48 | YOUNG: stage 0.8 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2167134 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.5874 last 0.5874 rows 30 | YOUNG: stage 0.2 h < 1 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-222474 | dsdv_slice_lepw_mus_C__t1 | 4_1_cts | 3.1 | last meaningful line 0.3 h ago (80/80 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2655192 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.6 | last meaningful line 0.1 h ago (338/339 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2680929 | dsdv_slice_lepw_mus_C__t1 | 3_5_place_dp | 3.6 | last meaningful line 1.0 h ago (59/59 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | dpkit-dsdv_slice_lepw_mus_C__t1-2702892 | dsdv_slice_lepw_mus_C__t1 | 5_1_grt | 3.6 | last meaningful line 0.1 h ago (325/339 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | dpkit-kv3_hgi_v5-3301478 | kv3_hgi_v5 | 4_1_cts | 3.5 | last meaningful line 0.1 h ago (6355/6355 lines) | YOUNG: evidence 1.2 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_kv_leaf__t3-4118309 | ot_s81sl_kv_leaf__t3 | 5_2_route | 6.3 | drt_violations best 36439 last 36439 rows 1 | YOUNG: evidence 5.3 h < 7.5 h |  |
| epyc8 | dpkit-ot_s81sl_leaf__t17-125946 | ot_s81sl_leaf__t17 | 5_2_route | 5.6 | drt_violations best 42391 last 42391 rows 1 | YOUNG: evidence 4.3 h < 7.5 h |  |
| epyc8 | dpkit-svc_hi_dsdv_svc_rs__t2-1931892 | svc_hi_dsdv_svc_rs__t2 | 5_1_grt | 2.5 | last meaningful line -0.0 h ago (15/15 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc8 | otc-1713706-23609 | 1713706 | route | 4.0 | last meaningful line 0.2 h ago (362/362 lines) | YOUNG: evidence 4.0 h < 7.5 h |  |
| epyc8 | so_2414432_short_c9f4a865d3 | so_2414432_short_c9f4a865d3 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc8 | so_2555756_ff_78556 | so_2555756_ff_78556 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_2555756_tt_78556 | so_2555756_tt_78556 | - | 0.2 |  | NO-DATA: no log found |  |
| epyc8 | so_3473841_pg_49084 | so_3473841_pg_49084 | s2close.queue | 0.9 | last meaningful line 0.5 h ago (3/3 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t0_20 | tiles_qc8r_tiles_t0_20 | drt | 0.5 | last meaningful line 0.0 h ago (706/706 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t1_17 | tiles_qc8r_tiles_t1_17 | drt | 0.5 | last meaningful line 0.0 h ago (643/643 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc8 | tiles_qc8r_tiles_t1_8 | tiles_qc8r_tiles_t1_8 | drt | 0.5 | last meaningful line 0.0 h ago (917/917 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-1957132 | hd_lep0N | 5_1_grt | 5.6 | last meaningful line 4.8 h ago (1388/2433 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2574655 | hd_lep0N | 5_1_grt | 2.2 | last meaningful line 1.2 h ago (1388/2417 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| epyc9 | dpkit-hd_lep0N-2575381 | hd_lep0N | 5_1_grt | 2.2 | last meaningful line 1.3 h ago (1388/2427 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc9 | otc-1196355-8349 | 1196355 | part10 | 0.5 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-1348062-2927 | 1348062 | part10 | 0.4 | last meaningful line 0.0 h ago (31/31 lines) | YOUNG: evidence 0.4 h < 7.5 h |  |
| epyc9 | otc-3151240-31042 | 3151240 | - | 16.0 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dp_dsdv_slice_lepe_mu_LP__t2-3207670 | s2eco-dp_dsdv_slice_lepe_mu_LP__t2 | - | 2.0 |  | NO-DATA: no log found |  |
| epyc9 | so_319256_ff_68057 | so_319256_ff_68057 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (14/14 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | so_319256_tt_68057 | so_319256_tt_68057 | s2close.queue | 1.0 | last meaningful line 0.8 h ago (14/14 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_10 | tiles_qc8r_tiles_t0_10 | drt | 0.0 | last meaningful line 0.0 h ago (337/337 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_16 | tiles_qc8r_tiles_t0_16 | drt | 0.5 | last meaningful line 0.0 h ago (700/700 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_17 | tiles_qc8r_tiles_t0_17 | drt | 0.6 | last meaningful line 0.0 h ago (461/461 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_18 | tiles_qc8r_tiles_t0_18 | drt | 0.5 | last meaningful line 0.0 h ago (317/317 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t0_19 | tiles_qc8r_tiles_t0_19 | drt | 0.6 | last meaningful line 0.0 h ago (385/385 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_16 | tiles_qc8r_tiles_t1_16 | drt | 0.5 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_18 | tiles_qc8r_tiles_t1_18 | drt | 0.5 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_19 | tiles_qc8r_tiles_t1_19 | drt | 0.5 | last meaningful line 0.0 h ago (324/324 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_20 | tiles_qc8r_tiles_t1_20 | drt | 0.5 | last meaningful line 0.0 h ago (748/748 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_21 | tiles_qc8r_tiles_t1_21 | drt | 0.5 | last meaningful line 0.0 h ago (726/726 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_22 | tiles_qc8r_tiles_t1_22 | drt | 0.5 | last meaningful line 0.0 h ago (708/708 lines) | YOUNG: evidence 0.5 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t1_36 | tiles_qc8r_tiles_t1_36 | drt | 0.0 | last meaningful line 0.0 h ago (6/6 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_16 | tiles_qc8r_tiles_t2_16 | drt | 0.2 | last meaningful line 0.0 h ago (321/321 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_17 | tiles_qc8r_tiles_t2_17 | drt | 0.3 | last meaningful line 0.0 h ago (323/323 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_18 | tiles_qc8r_tiles_t2_18 | drt | 0.3 | last meaningful line 0.0 h ago (379/379 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_19 | tiles_qc8r_tiles_t2_19 | drt | 0.3 | last meaningful line 0.0 h ago (258/258 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_2 | tiles_qc8r_tiles_t2_2 | drt | 0.2 | last meaningful line 0.0 h ago (447/447 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_20 | tiles_qc8r_tiles_t2_20 | drt | 0.2 | last meaningful line 0.0 h ago (346/346 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_21 | tiles_qc8r_tiles_t2_21 | drt | 0.2 | last meaningful line 0.0 h ago (542/542 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | tiles_qc8r_tiles_t2_24 | tiles_qc8r_tiles_t2_24 | drt | 0.2 | last meaningful line 0.0 h ago (327/327 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | acl-4171956 | acl | s2close.queue | 0.2 | last meaningful line 0.2 h ago (14/14 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | affectionate_feistel | affectionate_feistel | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | dpkit-dsdv_slice_lepw_mus_C__t1-63306 | dsdv_slice_lepw_mus_C__t1 | 2_4_floorplan_pdn | 0.2 | last meaningful line 0.0 h ago (34/34 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| intel2 | dpkit-kv3_hub_C-1918144 | kv3_hub_C | 3_1_place_gp_skip_io | 9.5 | overflow best 0.4432 last 0.4432 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t33-3842494 | ot_s81sl_leaf__t33 | 3_3_place_gp | 4.8 | overflow best 0.301 last 0.4085 rows 529 | YOUNG: evidence 4.3 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t36-1652642 | ot_s81sl_leaf__t36 | 5_1_grt | 3.6 | last meaningful line 1.0 h ago (289/1306 lines) | YOUNG: evidence 1.6 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t45-3968293 | ot_s81sl_leaf__t45 | 5_2_route | 4.8 | drt_violations best 39351 last 39351 rows 1 | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t62-2273363 | ot_s81sl_leaf__t62 | 5_1_grt | 1.2 | last meaningful line 0.7 h ago (282/1287 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| intel2 | dpkit-ot_s81sl_leaf__t7-1688230 | ot_s81sl_leaf__t7 | 5_1_grt | 3.5 | last meaningful line 1.0 h ago (289/1308 lines) | YOUNG: evidence 1.5 h < 7.5 h |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 5_2_route | 25.6 | drt_violations best 89375 last 89375 rows 1 | YOUNG: evidence 5.9 h < 7.5 h |  |
| intel2 | kvarea-coretx-saface | kvarea-coretx-saface | sa_face.outer | 1.4 | last meaningful line 1.3 h ago (12/12 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| intel2 | otc-364429-23610 | 364429 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | otc-364431-22179 | 364431 | - | 0.0 |  | NO-DATA: no log found |  |
| intel2 | so_2259065_pg_84122 | so_2259065_pg_84122 | s2close.queue | 0.8 | last meaningful line 0.5 h ago (4/4 lines) | YOUNG: evidence 0.8 h < 7.5 h |  |
| intel2 | so_2563699_short_1576d6adc8 | so_2563699_short_1576d6adc8 | - | 0.5 |  | NO-DATA: no log found |  |
| intel3 | otc-487385-16580 | 487385 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-488309-16907 | 488309 | deck_pin | 0.7 | last meaningful line 0.6 h ago (1/1 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| intel3 | otc-488757-25664 | 488757 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-489465-14567 | 489465 | macros_only.clip | 0.7 |  | NO-DATA: empty log |  |
| intel3 | otc-783763-21871 | 783763 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv74ebbc00-125856 | col_h10_r1__t1 | 5_2_route | 6.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-151279 | col_h10_r1__t1 | abstract_exact | 6.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-724187 | col_h9_r0_p3__t1 | 5_2_route | 8.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-3579951 | col_h9_r1__t1 | 5_2_route | 7.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-3078499 | col_h10_r0_p4__t1 | 5_2_route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-3068325 | col_h9_r0_p4__t1 | 5_2_route | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p5__t1__pvc1b82625-3060727 | col_h9_r0_p5__t1 | 5_1_grt | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3152764 | col_h9_r1__t1 | 5_2_route | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-3133859 | col_h9_r1__t1 | 5_2_route | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3147833 | col_h9_r1__t1 | 5_2_route | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | abstract_exact | 17.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p5__t1__pv8995e794-1667635 | col_h9_r0_p5__t1 | abstract_exact | 15.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_2_route | 22.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 5_2_route | 18.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 5_2_route | 19.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | abstract_exact | 26.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | abstract_exact | 26.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p5__t1__pvbca8d846-2707503 | col_h9_r0_p5__t1 | abstract_exact | 16.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-4145865 | col_h9_r1__t1 | 5_2_route | 15.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-1534172 | col_h10_r1__t1 | 5_2_route | 3.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-32458 | col_h9_r0_p2__t1 | 4_1_cts | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898-1759267 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 1.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | abstract_exact | 22.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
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
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 25.8 | last meaningful line 14.8 h ago (1475/2485 lines) | PROGRESS: computing (0.99 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 28.0 | last meaningful line 10.3 h ago (14715/14715 lines) | PROGRESS: computing (1.04 cores), quiet 10.25 h < 12 h: silence is not a stall while the C |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l0_we96f11-3711157 | qfd_qc_su_lane_w_l0_we96f11 | 3_5_place_dp | 0.7 | repair_Violations best 0 last 0 rows 8 | PROGRESS: repair_Violations reached 0 |  |
| epyc7 | kqc-qfd_qc_su_lane_w_l2_w3e1dda-3711824 | qfd_qc_su_lane_w_l2_w3e1dda | 3_5_place_dp | 0.7 | repair_Violations best 0 last 0 rows 12 | PROGRESS: repair_Violations reached 0 |  |
| intel2 | dpkit-ot_s81sl_leaf__t1-1717573 | ot_s81sl_leaf__t1 | 5_1_grt | 3.5 | grt_overflow best 0 last 0 rows 2 | PROGRESS: grt_overflow reached 0 |  |
| intel2 | dpkit-ot_s81sl_leaf__t75-1965964 | ot_s81sl_leaf__t75 | 3_3_place_gp | 7.4 | overflow best 0.299 last 0.3059 rows 680 | before-window best 0.6243, window best 0.299 | PROGRESS: overflow improved 52.1 % in window |  |
| intel2 | dpkit-ot_s81sl_leaf__t8-2235491 | ot_s81sl_leaf__t8 | 3_3_place_gp | 7.3 | overflow best 0.2993 last 0.6313 rows 584 | before-window best 0.5928, window best 0.2993 | PROGRESS: overflow improved 49.5 % in window |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_2_route | 28.0 | drt_violations best 92574 last 92574 rows 1 | before-window best 92574, window best 92574 | PROGRESS: drt_violations: active iteration at 21813 < best completed total 92574 (in-itera |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv799da6f8-132509 | col_h10_r1__t1 | 5_1_grt | 6.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-141073 | col_h10_r1__t1 | 5_1_grt | 6.7 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67-3244645 | col_h9_r0_p2__t1 | 4_2_tapbal_grt | 4.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-3562182 | col_h9_r0_p5__t1 | 5_1_grt | 7.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv7808008f-510518 | col_h9_r0_p6__t1 | 5_2_route | 3.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8241ebb8-870500 | col_h9_r0_p6__t1 | 5_2_route | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv87853a7e-506568 | col_h9_r0_p6__t1 | 5_2_route | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv8d617470-1315637 | col_h9_r0_p6__t1 | 5_1_grt | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pv9da72aa7-891892 | col_h9_r0_p6__t1 | 5_2_route | 3.1 |  | PAUSED: container cgroup froze during the scan |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvb38a9d6c-1447765 | col_h9_r0_p6__t1 | 5_2_route | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvbdbd69f2-1164164 | col_h9_r0_p6__t1 | 5_2_route | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvde240d6d-1383190 | col_h9_r0_p6__t1 | 5_2_route | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r0_p6__t1__pvea45abf3-1400684 | col_h9_r0_p6__t1 | 5_2_route | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4bd36c74-3977003 | col_h9_r1__t1 | 5_2_route | 6.9 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv2f87774f-3898367 | col_h9_r2__t1 | 5_2_route | 7.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-col_h9_r2__t1__clce45cab5__pv7b8853b5-3914494 | col_h9_r2__t1 | 5_2_route | 7.0 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | dpkit-kv3_hgi_v5-1827714 | kv3_hgi_v5 | 3_5_place_dp | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-1834037 | kv3_hgi_v5 | 3_4_place_resized | 2.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hgi_v5-1868330 | kv3_hgi_v5 | 3_1_place_gp_skip_io | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | otc-689966-2187 | 689966 | s2close.queue | 3.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-dp_ot_s81sl_leaf__t54__cl501e5681-1647906 | s2eco-dp_ot_s81sl_leaf__t54 | - | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc10 | s81disp-tap-t54-drt-449017 | s81disp-tap-t54-drt | - | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-713388 | slw_su_c | 3_3_place_gp | 14.6 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | dpkit-col_h9_r0_p6__t1__pv0012ba28-3056373 | col_h9_r0_p6__t1 | 4_1_cts | 0.1 |  | PAUSED: container cgroup froze during the scan |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 5_2_route | 22.9 |  | PAUSED: Docker reports the container paused |  |
| epyc14 | otc-1044319-1927 | 1044319 | gold_b.ys | 2.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1110870-18294 | 1110870 | gold_b.ys | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1226959-21895 | 1226959 | gold_b.ys | 2.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1623229-4129 | 1623229 | gold_b.ys | 1.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-1890162-8934 | 1890162 | gate_b.ys | 1.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-647635-23789 | 647635 | lec | 2.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-739782-19709 | 739782 | run | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-786325-11149 | 786325 | lec | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-823066-14982 | 823066 | gold_b.ys | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-895944-15363 | 895944 | gold_b.ys | 2.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-964023-14038 | 964023 | gate_b.ys | 2.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-bk_sel__t2-1984721 | bk_sel__t2 | 5_2_route | 3.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv2744f675-1829485 | col_h9_r0_p2__t1 | abstract_exact | 15.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v1__cl141fc26e-3345715 | kv3_hgi_v1 | 3_3_place_gp | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-kv3_hgi_v1__cl141fc26e-3910162 | kv3_hgi_v1 | 3_1_place_gp_skip_io | 0.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-ot_s81sl_kv_leaf__t5-248317 | ot_s81sl_kv_leaf__t5 | 3_3_place_gp | 16.6 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-1273934 | ot_s81sl_leaf__t54 | 2_4_floorplan_pdn | 16.0 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | dpkit-serdes__t14-576208 | serdes__t14 | 5_1_grt | 16.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-1983014 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 3.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-3598006 | svc_hi_dsdv_svc_rs__t2_att | 5_1_grt | 3.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-1340982-22910 | 1340982 | merged_0 | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-1341056-30034 | 1341056 | deck_pin | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | otc-2581740-5097 | 2581740 | - | 5.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-2587355-5345 | 2587355 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | otc-3750994-8262 | 3750994 | - | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | prd-s2eco-dp_hd_spn-2486759 | s2eco-dp_hd_spn | - | 1.5 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-kvt3-drt-1778591 | s81disp-tap-kvt3-drt | - | 3.3 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t23-drt-1779429 | s81disp-tap-t23-drt | - | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t25-drt-1777213 | s81disp-tap-t25-drt | - | 3.4 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t50-drt-1780060 | s81disp-tap-t50-drt | - | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t53-drt-1781115 | s81disp-tap-t53-drt | - | 2.9 |  | PAUSED: Docker reports the container paused |  |
| epyc7 | s81disp-tap-t55-drt-1782139 | s81disp-tap-t55-drt | - | 3.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc7 | s81disp-tap-t70-drt-1782621 | s81disp-tap-t70-drt | - | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | dpkit-cbx_q10__cl94a12200_h-612120 | cbx_q10 | 5_2_route | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1004731 | kv3_pc_v1 | 3_3_place_gp | 4.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-1445715 | ot_s81sl_leaf__t66 | 4_1_cts | 5.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-3696410 | slw_fe_v1 | 4_1_cts | 4.8 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | leaferr-pad-t44 | leaferr-pad-t44 | - | 10.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-2217699-26359 | 2217699 | - | 13.6 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-606978-15239 | 606978 | lec | 4.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-613225-24303 | 613225 | lec | 4.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-614045-17671 | 614045 | lec | 4.4 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | otc-624789-6809 | 624789 | lec | 4.3 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_kv3_io_cor_v1-1608428 | s2eco-dp_kv3_io_cor_v1 | - | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | prd-s2eco-dp_sle_fe_v2-911853 | s2eco-dp_sle_fe_v2 | - | 2.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-slw_hc2__cla3497502__cl16607c7a-64522b00 | s2eco-slw_hc2 | - | 3.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-tap-t1-drt-2797456 | s81disp-tap-t1-drt | - | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc8 | s81disp-tap-t51-drt-2810857 | s81disp-tap-t51-drt | - | 3.1 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | ap-render-so_1116212_short_35ca612ce7-1806369 | ap-render-so_1116212_short_35ca612ce7 | s2close.queue | 0.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvf1512c16-2179513 | col_h10_r2__t1 | 4_2_tapbal_grt | 2.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pvf9acce4c-1604367 | col_h9_r0_p1__t1 | 4_2_tapbal_grt | 5.8 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-dsdv_slice_c1x_C__t9-94094 | dsdv_slice_c1x_C__t9 | 5_1_grt | 15.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_ctl-1957333 | hd_ctl | 5_1_grt | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_host_e-1925256 | hd_host_e | 5_1_grt | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_mesh-1992549 | hd_mesh | 4_1_cts | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_st_n3_turn-2028942 | hd_st_n3_turn | 5_2_route | 2.6 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-hd_tile-2611373 | hd_tile | 5_1_grt | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-596636 | ot_s81sl_leaf__t24 | 5_2_route | 6.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t32-261091 | ot_s81sl_leaf__t32 | 3_3_place_gp | 6.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2333817 | ot_s81sl_leaf__t37 | 3_3_place_gp | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t37-2334911 | ot_s81sl_leaf__t37 | 3_3_place_gp | 2.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t43-375240 | ot_s81sl_leaf__t43 | 5_1_grt | 3.6 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t44__clf6cf8492-1022286 | ot_s81sl_leaf__t44 | 5_2_route | 6.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t56-2395988 | ot_s81sl_leaf__t56 | 3_3_place_gp | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-ot_s81sl_leaf__t68-4026918 | ot_s81sl_leaf__t68 | 5_2_route | 7.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t71-191849 | ot_s81sl_leaf__t71 | 5_2_route | 6.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-65572 | svc_hi_dsdv_svc_rs__t3_rs | 3_4_place_resized | 1.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_rs__t4_att-2521303 | svc_hi_dsdv_svc_rs__t4_att | 3_3_place_gp | 2.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 4_1_cts | 18.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 21.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-461409 | svc_lo_dsdv_svc_rs__t3 | 4_1_cts | 13.7 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 4_1_cts | 21.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 4_1_cts | 21.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 4_1_cts | 21.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | festive_babbage | festive_babbage | - | 0.5 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | kqc-qfd_dv_s5_ctl_repair4_leaf_nopr-2408504 | qfd_dv_s5_ctl_repair4_leaf_nopr | lec | 2.3 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l4_wd7e00f-820318 | qfd_qc_su_lane_w_l4_wd7e00f | 1_2_yosys | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l5_wc62a94-821404 | qfd_qc_su_lane_w_l5_wc62a94 | 1_2_yosys | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l6_w3b7dc5-820644 | qfd_qc_su_lane_w_l6_w3b7dc5 | 1_synth | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | kqc-qfd_qc_su_lane_w_l7_we89441-829123 | qfd_qc_su_lane_w_l7_we89441 | 1_synth | 0.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3042879-12296 | 3042879 | - | 2.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | otc-782644-26759 | 782644 | - | 3.4 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t34-4017229 | s2eco-dp_ot_s81sl_leaf__t34 | - | 1.0 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt4-drt-423023 | s81disp-tap-kvt4-drt | - | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-kvt5-drt-413972 | s81disp-tap-kvt5-drt | - | 3.2 |  | PAUSED: Docker reports the container paused |  |
| epyc9 | s81disp-tap-t12-drt-421702 | s81disp-tap-t12-drt | - | 3.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2651199 | col_h9_r0_p2__t1 | 4_1_cts | 1.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 22.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-ot_s81sl_leaf__t32-2053391 | ot_s81sl_leaf__t32 | 3_3_place_gp | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | kvarea-coretx-r2 | kvarea-coretx-r2 | sa_face.outer | 1.6 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-cl23f6a148 | kvpc-clk-cl23f6a148 | reroute | 3.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-pc_v3 | kvpc-clk-pc_v3 | reroute | 3.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-r877307f5d | kvpc-clk-r877307f5d | reroute | 3.2 |  | PAUSED: Docker reports the container paused |  |
| intel2 | kvpc-clk-r882954158 | kvpc-clk-r882954158 | reroute | 2.5 |  | PAUSED: Docker reports the container paused |  |
| intel2 | otc-2017112-14655 | 2017112 | - | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-dp_serdes__t12-2976307 | s2eco-dp_serdes__t12 | - | 0.7 |  | PAUSED: Docker reports the container paused |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-94934b6a | s2eco-ot_s81sl_leaf__t15-94934b6a | - | 4.3 |  | PAUSED: Docker reports the container paused |  |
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
