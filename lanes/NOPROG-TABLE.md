# NOPROG-TABLE (NOPROG-WATCHDOG, generated 2026-12-08 04:15 PST)

Window 6 h, improvement >= 2 % from best. Verdict counts: {'GRT-LABEL': 2, 'YOUNG': 66, 'NO-DATA': 32, 'KEEP': 110, 'PROGRESS': 16, 'PAUSED': 83}. Hosts without report: none.

| host | container | type | stage | age h | metric trend | verdict | action |
|---|---|---|---|---|---|---|---|
| epyc7 | dpkit-ot_s81sl_leaf__t24__cl81374cd8-4078503 | ot_s81sl_leaf__t24 | 5_1_grt | 2.2 | grt rounds 2 overflow 5:40853 -> 10:37665 | GRT-LABEL: DESIGN-FAIL: overflow 37665 at round 10 > 1000 |  |
| intel2 | dpkit-serdes__t3-2816176 | serdes__t3 | 5_1_grt | 11.0 | grt rounds 2 overflow 5:12052 -> 10:3099 | GRT-LABEL: DESIGN-FAIL: overflow 3099 at round 10 > 1000 |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r884969661-1741546 | kv3_pc_v1 | 5_2_route | 11.1 | drt_violations best 68657 last 68657 rows 1 | YOUNG: evidence 5.4 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c-2023051 | kv3_pc_v1 | 5_2_route | 9.5 | drt_violations best 68013 last 68013 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r817e6c402-197524 | kv3_pc_v1 | 5_2_route | 10.1 | last meaningful line 0.5 h ago (288/289 lines) | YOUNG: evidence 5.2 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8422a4b86-3183559 | kv3_pc_v1 | 5_2_route | 10.5 | drt_violations best 69690 last 69690 rows 1 | YOUNG: evidence 5.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8898d69cf-176986 | kv3_pc_v1 | 5_2_route | 10.1 | last meaningful line 0.5 h ago (290/291 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e08b358d-1840004 | kv3_pc_v1 | 5_2_route | 11.0 | last meaningful line 0.5 h ago (290/291 lines) | YOUNG: evidence 4.8 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3-3441690 | svc_hi_dsdv_svc_rs__t3 | 5_1_grt | 8.8 | last meaningful line 0.3 h ago (1481/1482 lines) | YOUNG: evidence 1.7 h < 7.5 h |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2941315 | svc_hi_dsdv_svc_rs__t3_rs | 5_1_grt | 9.1 | last meaningful line 2.8 h ago (2444/3452 lines) | YOUNG: evidence 6.4 h < 7.5 h |  |
| epyc10 | otc-1732746-31850 | 1732746 | - | 0.5 |  | NO-DATA: no log found |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-2432992 | dsdv_slice_c1x_C__t9 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.8698 last 0.8698 rows 12 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_c1x_C__t9-2455775 | dsdv_slice_c1x_C__t9 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-2432790 | dsdv_slice_lepw_mus_C__t1 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9028 last 0.9178 rows 14 | YOUNG: stage 0.1 h < 1 h |  |
| epyc13 | dpkit-dsdv_slice_lepw_mus_C__t1-2450589 | dsdv_slice_lepw_mus_C__t1 | 2_4_floorplan_pdn | 0.3 | last meaningful line 0.0 h ago (99/99 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r84d0332e1-573989 | kv3_pc_v1 | 5_2_route | 11.1 | last meaningful line 0.8 h ago (292/293 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8afe1e027-1035844 | kv3_pc_v1 | 5_2_route | 6.8 | drt_violations best 68765 last 68765 rows 1 | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl4ea58a5c__r8c9cba7ae-447042 | kv3_pc_v1 | 5_2_route | 11.1 | last meaningful line 0.5 h ago (291/292 lines) | YOUNG: evidence 4.4 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r87bd89c1f-3185748 | kv3_pc_v1 | 5_2_route | 3.0 | last meaningful line 0.5 h ago (277/278 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8c6505067-3185838 | kv3_pc_v1 | 5_2_route | 3.3 | last meaningful line 0.5 h ago (280/281 lines) | YOUNG: evidence 1.8 h < 7.5 h |  |
| epyc13 | dpkit-kv3_pc_v1__cl7f648944__r8f64f1de3-1471041 | kv3_pc_v1 | 5_2_route | 6.2 | last meaningful line 0.8 h ago (294/295 lines) | YOUNG: evidence 4.6 h < 7.5 h |  |
| epyc13 | dpkit-kv3_sys_c-2464655 | kv3_sys_c | 5_1_grt | 0.3 | last meaningful line 0.0 h ago (1150/1150 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t38-660051 | ot_s81sl_leaf__t38 | 3_5_place_dp | 2.3 | last meaningful line 1.3 h ago (49/49 lines) | YOUNG: evidence 1.3 h < 7.5 h |  |
| epyc13 | dpkit-ot_s81sl_leaf__t57-2436704 | ot_s81sl_leaf__t57 | 3_3_place_gp | 0.3 | last meaningful line 0.0 h ago (345/345 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc13 | dpkit-serdes__t14-675196 | serdes__t14 | 5_2_route | 11.0 | last meaningful line 0.5 h ago (340/341 lines) | YOUNG: evidence 3.9 h < 7.5 h |  |
| epyc13 | dpkit-slw_su_c__cl92142dac-1603169 | slw_su_c | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (297/298 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t1-3343650 | svc_hi_dsdv_svc_rs__t1 | 5_1_grt | 8.8 | last meaningful line 1.3 h ago (328/330 lines) | YOUNG: evidence 2.5 h < 7.5 h |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5-3361631 | svc_hi_dsdv_svc_rs__t5 | 5_1_grt | 8.8 | last meaningful line 3.2 h ago (1300/2307 lines) | YOUNG: evidence 5.0 h < 7.5 h |  |
| epyc13 | otc-2064794-26122 | 2064794 | sqh_s2 | 0.7 | last meaningful line 0.5 h ago (6/6 lines) | YOUNG: evidence 0.7 h < 7.5 h |  |
| epyc13 | otc-2704311-8624 | 2704311 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | otc-2704317-30047 | 2704317 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-hd_lep0N_w-1681da30 | s2eco-hd_lep0N_w-1681da30 | - | 2.2 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-kit-c1125d8b | s2eco-kit-c1125d8b | - | 4.8 |  | NO-DATA: no log found |  |
| epyc13 | prd-s2eco-ot_s81sl_leaf__t34-f0bd7022 | s2eco-ot_s81sl_leaf__t34-f0bd7022 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc13 | so_2271299_pg_39311 | so_2271299_pg_39311 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc14 | cfg7-4797f012c5223d04 | cfg7-4797f012c5223d04 | 5cf8b78f6ea476b00d8589ca31ef2979e4a801d4b3e4bcb3219bd7612ddbb2b4 | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | msweep-87de3decb61ca843 | msweep-87de3decb61ca843 | 5cf8b78f6ea476b00d8589ca31ef2979e4a801d4b3e4bcb3219bd7612ddbb2b4 | 0.2 | last meaningful line 0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc14 | otc-4086854-7129 | 4086854 | cuts | 0.1 | last meaningful line 0.1 h ago (4/4 lines) | YOUNG: evidence 0.1 h < 7.5 h |  |
| epyc14 | so_3644911_ff_12464 | so_3644911_ff_12464 | sqh_s2 | 1.0 | last meaningful line 1.0 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_3644911_tt_12464 | so_3644911_tt_12464 | sqh_s2 | 1.0 | last meaningful line 1.0 h ago (2/2 lines) | YOUNG: evidence 1.0 h < 7.5 h |  |
| epyc14 | so_4161921_ff_3280 | so_4161921_ff_3280 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc14 | so_4161921_tt_3280 | so_4161921_tt_3280 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc7 | acl-607276 | acl | 5_2_route | 2.1 | last meaningful line 0.8 h ago (286/287 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-dsdv_slice_lepe_nh_mus_C__t1-3150202 | dsdv_slice_lepe_nh_mus_C__t1 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.3882 last 0.3882 rows 35 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-dsdv_slice_lepw_mu_C__t1-2942454 | dsdv_slice_lepw_mu_C__t1 | 3_3_place_gp | 0.5 | last meaningful line 0.0 h ago (46/46 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v3-3130819 | kv3_hgi_v3 | 5_1_grt | 0.4 | last meaningful line 0.0 h ago (368/382 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hgi_v4-2460335 | kv3_hgi_v4 | 3_3_place_gp | 5.9 | overflow best 0.0999 last 0.0999 rows 45 | YOUNG: stage 0.5 h < 1 h |  |
| epyc7 | dpkit-kv3_hgi_v6-3580678 | kv3_hgi_v6 | 3_4_place_resized | 1.7 | last meaningful line 0.0 h ago (47/47 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hroot-3814651 | kv3_hroot | 5_1_grt | 8.0 | last meaningful line 0.2 h ago (272/1279 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc7 | dpkit-kv3_hub_Wi-1856054 | kv3_hub_Wi | 2_1_floorplan | 1.2 | last meaningful line 0.5 h ago (1424/1424 lines) | YOUNG: evidence 0.9 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-1766531 | kv3_pc_v1 | 3_4_place_resized | 1.2 | last meaningful line 0.0 h ago (33/33 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-kv3_pc_v1__cl7f648944__r8d9b5d53e-361864 | kv3_pc_v1 | 5_2_route | 7.4 | last meaningful line 0.8 h ago (286/287 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t13-4078248 | ot_s81sl_leaf__t13 | 4_1_cts | 2.5 | last meaningful line 0.3 h ago (5326/5326 lines) | YOUNG: evidence 0.6 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3-2563351 | ot_s81sl_leaf__t40 | 5_2_route | 2.1 | last meaningful line 0.1 h ago (280/281 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t40__clf8bbdae1-3094811 | ot_s81sl_leaf__t40 | 3_3_place_gp | 0.4 | overflow best 0.652 last 0.652 rows 18 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t44__clf4ea6d4b-2484322 | ot_s81sl_leaf__t44 | 3_4_place_resized | 0.8 | last meaningful line 0.0 h ago (220/220 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t54__cl501e5681-3608368 | ot_s81sl_leaf__t54 | 2_3_floorplan_tapcell | 0.1 | last meaningful line -0.0 h ago (45/45 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-ot_s81sl_leaf__t74-3610801 | ot_s81sl_leaf__t74 | 2_1_floorplan | 0.1 | last meaningful line -0.0 h ago (7/7 lines) | YOUNG: evidence 0.0 h < 7.5 h |  |
| epyc7 | dpkit-serdes__t14-3087439 | serdes__t14 | 2_4_floorplan_pdn | 0.4 | last meaningful line 0.1 h ago (108/108 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-2974341 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 3_3_place_gp | 0.5 | overflow best 0.6372 last 0.6372 rows 23 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2-3030441 | svc_hi_dsdv_svc_rs__t2 | 3_1_place_gp_skip_io | 0.4 | overflow best 0.6407 last 0.6407 rows 29 | YOUNG: stage 0.2 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t2_att-2606991 | svc_hi_dsdv_svc_rs__t2_att | 3_3_place_gp | 0.7 | overflow best 0.6335 last 0.6335 rows 28 | YOUNG: stage 0.3 h < 1 h |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t3_rs-2974222 | svc_hi_dsdv_svc_rs__t3_rs | 3_3_place_gp | 0.5 | overflow best 0.3002 last 0.3156 rows 49 | YOUNG: stage 0.4 h < 1 h |  |
| epyc7 | np-3431737 | np | - | 0.2 |  | NO-DATA: no log found |  |
| epyc7 | otc-2114552-6296 | 2114552 | - | 1.1 |  | NO-DATA: no log found |  |
| epyc7 | otc-3365390-23495 | 3365390 | slice_station__t29__cl2e5c855a | 0.2 |  | NO-DATA: empty log |  |
| epyc7 | otc-3697989-7023 | 3697989 | slice_station__t29__cl2e5c855a | 0.0 |  | NO-DATA: empty log |  |
| epyc7 | s81disp-eco-t70le | s81disp-eco-t70le | - | 1.2 |  | NO-DATA: no log found |  |
| epyc7 | so_2424994_ff_81959 | so_2424994_ff_81959 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_2424994_tt_81959 | so_2424994_tt_81959 | - | 0.9 |  | NO-DATA: no log found |  |
| epyc7 | so_2765624_pg_41676 | so_2765624_pg_41676 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | dpkit-cbx_q10__cl89936551_h-1875587 | cbx_q10 | 5_1_grt | 1.2 | last meaningful line 0.0 h ago (267/273 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | otc-1174856-25401 | 1174856 | 5_2_route | 11.1 | last meaningful line 0.7 h ago (1307/1308 lines) | YOUNG: evidence 2.7 h < 7.5 h |  |
| epyc8 | prd-s2eco-dp_cbx_q10__cl89936551_h-3393442 | s2eco-dp_cbx_q10 | 5_1_grt | 0.7 | last meaningful line 0.0 h ago (267/273 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | prd-s2eco-ot_s81sl_kv_leaf__t1-63f32ca8 | s2eco-ot_s81sl_kv_leaf__t1-63f32ca8 | route | 1.4 | last meaningful line 0.2 h ago (433/433 lines) | YOUNG: evidence 1.4 h < 7.5 h |  |
| epyc8 | prd-s2eco-t1clfe_br-d8060630 | s2eco-t1clfe_br-d8060630 | - | 1.5 |  | NO-DATA: no log found |  |
| epyc8 | s81disp-eco-t11hc | s81disp-eco-t11hc | - | 6.0 |  | NO-DATA: no log found |  |
| epyc8 | so_1128063_ff_69541 | so_1128063_ff_69541 | generate_abstract | 0.6 | last meaningful line 0.1 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_1128063_tt_69541 | so_1128063_tt_69541 | generate_abstract | 0.6 | last meaningful line 0.1 h ago (78/78 lines) | YOUNG: evidence 0.3 h < 7.5 h |  |
| epyc8 | so_2264030_pg_74306 | so_2264030_pg_74306 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2485468_pg_20452 | so_2485468_pg_20452 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc8 | so_2578004_ff_9301 | so_2578004_ff_9301 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_2578004_tt_9301 | so_2578004_tt_9301 | - | 0.3 |  | NO-DATA: no log found |  |
| epyc8 | so_526391_pg_41592 | so_526391_pg_41592 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2_rs-3931368 | svc_hi_dsdv_svc_pvso_entry__t2_rs | 5_1_grt | 8.9 | last meaningful line 1.8 h ago (1304/2311 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| epyc9 | otc-1799184-10467 | 1799184 | qc6_wait | 0.1 |  | NO-DATA: empty log |  |
| epyc9 | pdgate-1907282 | pdgate | 3_1_place_gp_skip_io | 0.0 | overflow best 0.9932 last 0.9932 rows 1 | YOUNG: stage 0.0 h < 1 h |  |
| epyc9 | prd-s2eco-cbx_q10__cl94a12200_h-9e774245 | s2eco-cbx_q10 | - | 0.1 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424-c66043f2 | s2eco-dsdv_slice_lepw_mu_LP__t2-route-renewed-glider-2535403-1796624424-c66043f2 | - | 1.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-kit-26395caf | s2eco-kit-26395caf | - | 0.4 |  | NO-DATA: no log found |  |
| epyc9 | prd-s2eco-kit-8bcd514b | s2eco-kit-8bcd514b | s2close.queue | 2.1 | last meaningful line 1.8 h ago (7/7 lines) | YOUNG: evidence 2.1 h < 7.5 h |  |
| epyc9 | prd-s2eco-phy__t1-88e4da54 | s2eco-phy__t1-88e4da54 | - | 1.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1467676_pg_68547 | so_1467676_pg_68547 | - | 0.0 |  | NO-DATA: no log found |  |
| epyc9 | so_1680636_ff_40321 | so_1680636_ff_40321 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| epyc9 | so_1680636_tt_40321 | so_1680636_tt_40321 | s2close.queue | 0.2 | last meaningful line 0.2 h ago (1/1 lines) | YOUNG: evidence 0.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r825eb3cd0-2616138 | kv3_pc_v1 | 5_2_route | 11.0 | last meaningful line 1.2 h ago (278/279 lines) | YOUNG: evidence 3.4 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v1__cl7f648944__r8b2213035-2613500 | kv3_pc_v1 | 5_2_route | 11.0 | last meaningful line 0.7 h ago (280/281 lines) | YOUNG: evidence 3.2 h < 7.5 h |  |
| intel2 | dpkit-kv3_pc_v3-4113454 | kv3_pc_v3 | 5_2_route | 10.5 | last meaningful line 0.3 h ago (281/281 lines) | YOUNG: evidence 2.4 h < 7.5 h |  |
| intel2 | prd-s2eco-cbf_q00_s2-1aa6b8c8 | s2eco-cbf_q00_s2-1aa6b8c8 | - | 2.9 |  | NO-DATA: no log found |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t27-a92d0a39 | s2eco-ot_s81sl_leaf__t27-a92d0a39 | - | 5.6 |  | NO-DATA: no log found |  |
| epyc10 | dpkit-col_h10_r1__t1__cl95b37463__pv86f5e3b9-2702353 | col_h10_r1__t1 | 2_1_floorplan | 2.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv622a6f97-3640837 | col_h9_r0_p2__t1 | 5_1_grt | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pvd86cb19a-4080151 | col_h9_r0_p2__t1 | 5_1_grt | 8.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b-2656012 | col_h9_r0_p3__t1 | 4_1_cts | 3.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-3090485 | col_h9_r0_p3__t1 | 4_1_cts | 2.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv70731479-2554225 | col_h9_r0_p4__t1 | 5_2_route | 9.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvc6e5797f-2588540 | col_h9_r0_p5__t1 | 5_2_route | 9.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r0_p5__t1__pvee6f8140-4135789 | col_h9_r0_p5__t1 | 5_2_route | 8.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv152ea348-2103070 | col_h9_r1__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv2f96c04f-1440083 | col_h9_r1__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv47efee8f-3123127 | col_h9_r1__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv62bca836-3134022 | col_h9_r1__t1 | 5_2_route | 9.0 |  | KEEP: col_h9_r1__t1__cl49d7a23e__pv62bca836	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv7466df46-2542665 | col_h9_r1__t1 | 5_2_route | 9.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9a5bd576-2565014 | col_h9_r1__t1 | generate_abstract | 9.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc25aad1b-3141620 | col_h9_r1__t1 | 5_2_route | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__cl49d7a23e__pve3f8a86c-2564990 | col_h9_r1__t1 | 5_2_route | 9.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | dpkit-col_h9_r1__t1__clf32cde8d__pvee46d7b8-1469819 | col_h9_r1__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | phscan-3459220 | phscan | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc10 | so_2225947_short_02d4463061 | so_2225947_short_02d4463061 | generate_abstract | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvd7af8531-2034243 | col_h10_r0_p1__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc-2035915 | col_h10_r0_p1__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h10_r1__t1__cl95b37463__pv1a6ec9c2-2038234 | col_h10_r1__t1 | 5_2_route | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p1__t1__pvb49c16c8-3530981 | col_h9_r0_p1__t1 | 5_2_route | 17.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pv6882e5ea-3769526 | col_h9_r0_p2__t1 | abstract_exact | 16.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | so_2012988_pg_19161 | so_2012988_pg_19161 | abstract_exact | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | ap-render-2243680ed4b5-3945315 | ap-render-2243680ed4b5 | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | ap-render-82f42dcbe815-2741274 | ap-render-82f42dcbe815 | - | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | ap-render-bdb26a610ebf-3951151 | ap-render-bdb26a610ebf | - | 0.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-2915310 | col_h10_r0_p4__t1 | 1_synth | 0.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pv07945c1e-4012469 | col_h10_r0_p4__t1 | 5_1_grt | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r0_p4__t1__pvcc166a6d-756583 | col_h10_r0_p4__t1 | 4_1_cts | 7.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pv16277ca6-2467910 | col_h10_r2__t1 | stage1 | 12.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv4c1f67ff-2497347 | col_h10_r2__t1 | stage1 | 12.0 |  | KEEP: col_h10_r2__t1__cl99efd374__pv4c1f67ff	S81-COL-INHERIT	representative (COORD 11- |  |
| epyc14 | dpkit-col_h10_r2__t1__cl99efd374__pv9ae398c2-545180 | col_h10_r2__t1 | 4_1_cts | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pva2793873-2738125 | col_h9_r0_p2__t1 | 3_4_place_resized | 2.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv13474472-2485558 | col_h9_r0_p3__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pv3544fb31-2496658 | col_h9_r0_p4__t1 | 5_2_route | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv461b5256-2660676 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv534ef85e-2664722 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv70f04488-2676677 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv87d52780-2679775 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv8ea75ee5-3545472 | col_h9_r1__t1 | 5_2_route | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pv9c5966b7-3572876 | col_h9_r1__t1 | 5_2_route | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva2370bfd-3587995 | col_h9_r1__t1 | 5_2_route | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pva7e46565-3598193 | col_h9_r1__t1 | 5_2_route | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvac06e607-3611640 | col_h9_r1__t1 | 4_2_tapbal_grt | 10.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadb6c679-2947510 | col_h9_r1__t1 | 5_2_route | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvafa6f454-2955288 | col_h9_r1__t1 | 5_2_route | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvbb600efe-2958658 | col_h9_r1__t1 | 5_2_route | 11.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc22584f3-2959647 | col_h9_r1__t1 | 5_2_route | 11.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pve273b259-3330235 | col_h9_r1__t1 | 5_2_route | 11.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvebe696ff-3336223 | col_h9_r1__t1 | 5_2_route | 10.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvf0f1ccb2-3388918 | col_h9_r1__t1 | 5_2_route | 10.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__cl49d7a23e__pvfed9fee6-3429150 | col_h9_r1__t1 | 5_2_route | 10.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv48cfde67-2722718 | col_h9_r1__t1 | 5_2_route | 11.8 |  | KEEP: col_h9_r1__t1__clf32cde8d__pv48cfde67	S81-COL-INHERIT	representative (COORD 11-1 |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pv63f488e9-3440470 | col_h9_r1__t1 | 5_2_route | 10.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r1__t1__clf32cde8d__pvd9381c1d-3504810 | col_h9_r1__t1 | 5_2_route | 10.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__cl774acf45__pv858fb2ba-4153284 | col_h9_r2__t1 | 4_1_cts | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4-545285 | col_h9_r2__t1 | 4_1_cts | 5.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | dpkit-col_h9_r2__t1__clce45cab5__pvb3f647ea-2515968 | col_h9_r2__t1 | abstract_exact | 12.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_4157926_ff_17009 | so_4157926_ff_17009 | s2close.queue | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc14 | so_4157926_tt_17009 | so_4157926_tt_17009 | s2close.queue | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | dpkit-col_h9_r0_p1__t1__pv8c197f8e-3585649 | col_h9_r0_p1__t1 | 4_1_cts | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc7 | otc-3586280-15415 | 3586280 | s2ac2 | 0.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pv697f40c9-3198987 | col_h9_r0_p1__t1 | 5_1_grt | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p1__t1__pvb3e2a60a-3206420 | col_h9_r0_p1__t1 | 5_1_grt | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pvabc9823e-3176888 | col_h9_r0_p2__t1 | 5_1_grt | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-2578954 | col_h9_r0_p3__t1 | 5_2_route | 9.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2497476 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 3.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba-2533380 | col_h9_r0_p3__t1 | 4_1_cts | 1.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pv5c8f2166-2523742 | col_h9_r0_p5__t1 | 3_4_place_resized | 3.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r0_p5__t1__pvf731e6ec-2663584 | col_h9_r0_p5__t1 | 5_2_route | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pv58f6356d-2657706 | col_h9_r1__t1 | abstract_exact | 6.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | dpkit-col_h9_r1__t1__cl49d7a23e__pvadbd1880-4099495 | col_h9_r1__t1 | abstract_exact | 9.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc8 | so_3074945_pg_36285 | so_3074945_pg_36285 | abstract_exact | 0.0 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl574cc59d__pv67036687-2401604 | col_h10_r0_p1__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r0_p1__t1__cl911743eb-1706611 | col_h10_r0_p1__t1 | 5_1_grt | 10.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3217485 | col_h10_r1__t1 | 4_1_cts | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h10_r1__t1__cld01bb4ae-2425384 | col_h10_r1__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p1__t1__pva2e3974f-3762902 | col_h9_r0_p1__t1 | 3_5_place_dp | 1.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p2__t1__cl0045af7b__pve183b536-2217801 | col_h9_r0_p2__t1 | 4_1_cts | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b-1170816 | col_h9_r0_p3__t1 | 4_1_cts | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pv8d734760-2868754 | col_h9_r0_p3__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079-4049199 | col_h9_r0_p3__t1 | 3_3_place_gp | 1.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl31d0dc4b-2218054 | col_h9_r0_p3__t1 | 4_2_tapbal_grt | 2.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47-2870239 | col_h9_r0_p3__t1 | 5_2_route | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p3__t1__cl8ce97bcb__pvc11684b5-2871248 | col_h9_r0_p3__t1 | 5_1_grt | 9.4 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv91095415-2446838 | col_h9_r0_p4__t1 | 5_2_route | 9.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0a45e191-1257935 | col_h9_r1__t1 | 2_1_floorplan | 0.5 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pv36da905c-13851 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__cl49d7a23e__pvc382fb14-14896 | col_h9_r1__t1 | 4_2_tapbal_grt | 1.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r1__t1__clf32cde8d__pv3b9ba75c-2311871 | col_h9_r1__t1 | 5_2_route | 9.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | dpkit-col_h9_r2__t1__clc9ad8f7e__pvfef7c177-2211535 | col_h9_r2__t1 | 5_2_route | 2.9 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc9 | phscan-1499317 | phscan | 4_1_cts | 0.3 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pv0713a75a-3991082 | col_h10_r1__t1 | 5_2_route | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pva3a8bfd1-3990099 | col_h10_r1__t1 | 5_2_route | 8.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r1__t1__cl95b37463__pvce76611c-2828420 | col_h10_r1__t1 | 5_2_route | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h10_r2__t1__cl1f5d6c2a__pvcd889288-2820400 | col_h10_r2__t1 | abstract_exact | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pv5752c4ff-2843026 | col_h9_r0_p2__t1 | 5_2_route | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p2__t1__cl9f71e63d__pva4376595-2842579 | col_h9_r0_p2__t1 | 5_2_route | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__cl8ef405e8__pv89bf360c-3141719 | col_h9_r0_p4__t1 | 5_2_route | 5.7 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p4__t1__clcb2fbfe8__pvec137455-2841540 | col_h9_r0_p4__t1 | 5_2_route | 13.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r0_p5__t1__pvc93af856-945526 | col_h9_r0_p5__t1 | 5_2_route | 16.6 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv0bdbc3f3-2807207 | col_h9_r1__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv4593e8e5-2744625 | col_h9_r1__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv637e5d47-2501352 | col_h9_r1__t1 | 5_2_route | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv6c1e320a-2815773 | col_h9_r1__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pv88891f20-2917794 | col_h9_r1__t1 | 5_2_route | 5.8 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | dpkit-col_h9_r1__t1__cl49d7a23e__pvb2dac3cf-2465782 | col_h9_r1__t1 | 5_2_route | 11.1 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| intel2 | so_3272325_short_380ed80f17 | so_3272325_short_380ed80f17 | scan | 0.2 |  | KEEP: col_h	COL-CREDIT	S81 flat columns 12-07: late GRT iterations take >35 min with n |  |
| epyc13 | dpkit-kv3_pc__cl5a95b461__r882954158-1515898 | kv3_pc | 5_2_route | 10.5 | drt_violations best 4 last 4 rows 12 | before-window best 53365, window best 4 | PROGRESS: drt_violations improved 100.0 % in window |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_pvso_entry__t2-3049715 | svc_hi_dsdv_svc_pvso_entry__t2 | 5_1_grt | 12.9 | last meaningful line 7.2 h ago (330/1339 lines) | PROGRESS: computing (0.97 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc13 | dpkit-svc_hi_dsdv_svc_rs__t5_att-504601 | svc_hi_dsdv_svc_rs__t5_att | 5_1_grt | 11.1 | last meaningful line 9.8 h ago (335/1345 lines) | PROGRESS: computing (0.99 cores) inside the bounded GRT extra-iteration loop, which prints |  |
| epyc13 | dpkit-svc_lo_dsdv_svc_rs__t4-626482 | svc_lo_dsdv_svc_rs__t4 | 4_1_cts | 11.0 | last meaningful line 0.5 h ago (158/158 lines) | PROGRESS: log still growing |  |
| epyc7 | dpkit-kv3_hub_Wo-1583484 | kv3_hub_Wo | 5_2_route | 18.9 | drt_violations best 61204 last 61204 rows 1 | before-window best 61204, window best 61204 | PROGRESS: drt_violations: active iteration at 12156 < best completed total 61204 (in-itera |  |
| epyc7 | dpkit-ot_s81sl_leaf__t53__clb66fa5cb-2182129 | ot_s81sl_leaf__t53 | 5_2_route | 11.3 | drt_violations best 6752 last 6752 rows 2 | before-window best 36384, window best 6752 | PROGRESS: drt_violations improved 81.4 % in window |  |
| epyc7 | dpkit-ot_s81sl_leaf__t68-2535480 | ot_s81sl_leaf__t68 | 5_2_route | 11.1 | drt_violations best 30478 last 30478 rows 1 | before-window best 30478, window best 30478 | PROGRESS: drt_violations: active iteration at 27327 < best completed total 30478 (in-itera |  |
| epyc7 | dpkit-svc_hi_dsdv_svc_rs__t1_rs-2173945 | svc_hi_dsdv_svc_rs__t1_rs | 5_2_route | 11.3 | last meaningful line 1.0 h ago (1312/1313 lines) | PROGRESS: log still growing |  |
| epyc7 | otc-2070320-12038 | 2070320 | eco19b | 9.5 | last meaningful line 0.1 h ago (300/300 lines) | PROGRESS: log still growing |  |
| epyc8 | dpkit-serdes__t15__cla3d02796-1465652 | serdes__t15 | 5_2_route | 11.0 | drt_violations best 91037 last 91037 rows 1 | before-window best 91037, window best 91037 | PROGRESS: drt_violations: active iteration at 16783 < best completed total 91037 (in-itera |  |
| epyc8 | dpkit-serdes__t4-1457132 | serdes__t4 | 5_2_route | 11.0 | drt_violations best 82990 last 82990 rows 1 | before-window best 82990, window best 82990 | PROGRESS: drt_violations: active iteration at 50433 < best completed total 82990 (in-itera |  |
| epyc8 | prd-s2eco-cbn_q00__cldbcda913-6de13814 | s2eco-cbn_q00 | sqh_pads | 6.3 | last meaningful line 6.3 h ago (6/6 lines) | PROGRESS: computing (3.58 cores), quiet 6.26 h < 12 h: silence is not a stall while the CP |  |
| epyc9 | dpkit-ot_s81sl_leaf__t3-254970 | ot_s81sl_leaf__t3 | 5_2_route | 10.9 | drt_violations best 85253 last 85253 rows 1 | before-window best 85253, window best 85253 | PROGRESS: drt_violations: active iteration at 54025 < best completed total 85253 (in-itera |  |
| epyc9 | dpkit-serdes__t16-40444 | serdes__t16 | 5_2_route | 11.0 | drt_violations best 10310 last 10310 rows 2 | before-window best 81343, window best 10310 | PROGRESS: drt_violations improved 87.3 % in window |  |
| intel2 | dpkit-sle_ctl__cla4f6f12f-584364 | sle_ctl | 5_2_route | 12.1 | last meaningful line 2.5 h ago (327/328 lines) | PROGRESS: log still growing |  |
| intel2 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1-3720864 | svc_hi_dsdv_svc_pvso_entry__t1 | 4_1_cts | 8.8 | last meaningful line 5.8 h ago (13262/13262 lines) | PROGRESS: log still growing |  |
| epyc10 | ap-render-otc-1962570-9081-1976972 | ap-render-otc-1962570-9081 | dump | 0.2 | last meaningful line 0.2 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-dsdv_slice_iq_C__t1-1742904 | dsdv_slice_iq_C__t1 | 2_1_floorplan | 0.1 | last meaningful line -0.0 h ago (66/66 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_hg_v1p6-3339265 | kv3_hg_v1p6 | 4_1_cts | 0.2 | last meaningful line 0.1 h ago (7226/7226 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-kv3_pc_v1__cl7f648944__r8e7d31598-3525776 | kv3_pc_v1 | 3_1_place_gp_skip_io | 0.2 | overflow best 0.8335 last 0.9064 rows 19 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-ot_s81sl_leaf__t69-2786411 | ot_s81sl_leaf__t69 | 3_3_place_gp | 3.0 | last meaningful line 0.2 h ago (31/31 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-serdes__t15__cla2127225-1742792 | serdes__t15 | synth_odb_v | 0.1 | last meaningful line 0.0 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_pvso_entry__t1_rs-2788825 | svc_hi_dsdv_svc_pvso_entry__t1_rs | 3_3_place_gp | 0.2 | overflow best 0.7465 last 0.7465 rows 26 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | dpkit-svc_hi_dsdv_svc_rs__t6-3473700 | svc_hi_dsdv_svc_rs__t6 | 5_1_grt | 8.8 | last meaningful line 0.3 h ago (1358/1358 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_-3943251-lec | kvcore-qkd_ectlk_q0_tagcap__302.4x172.8_ | lec | 34.7 | LEC last write 10.3 h ago | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-1962570-9081 | 1962570 | trim_db | 0.3 | last meaningful line 0.3 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | otc-2306980-14236 | 2306980 | extract | 0.0 | last meaningful line 0.0 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | ppr-dpkit-kv3_pc_v1__cl4ea58a5c__r8ef700d7c--2746608 | ppr-dpkit-kv3_pc_v1 | 5_2_route | 6.4 | drt_violations best 68013 last 68013 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc10 | prd-s2eco-kv3_pc__cl254f2e73__r872e39b5a-route-civil-redfish-1563481-1796636096-eee57638 | s2eco-kv3_pc | - | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-hd_spn-e7128daa | s2eco-hd_spn-e7128daa | - | 4.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc13 | prd-s2eco-ot_s81sl_leaf__t54__cl501e5681-b8e1c2ad | s2eco-ot_s81sl_leaf__t54 | - | 1.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | ap-render-4bf82ec6fef2-3188927 | ap-render-4bf82ec6fef2 | dump | 2.0 | last meaningful line 1.8 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | ap-render-a2b2e8a50c69-1512300 | ap-render-a2b2e8a50c69 | dump | 5.8 | last meaningful line 4.1 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi-2814781 | kv3_hgi | port_bind | 0.6 | last meaningful line 0.6 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v1__cl141fc26e-2815534 | kv3_hgi_v1 | selrange | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | dpkit-kv3_hgi_v2__cle0015330-2819120 | kv3_hgi_v2 | port_bind | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | ladder-hg-p124M11-3860152 | ladder-hg-p124M11 | grt | 0.6 | last meaningful line 0.5 h ago (25/25 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-2681368-9259 | 2681368 | merged_12 | 3.1 | last meaningful line 0.0 h ago (110/110 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-4061072-8125 | 4061072 | macros_only.clip | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-4077738-16613 | 4077738 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-4120785-20426 | 4120785 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-4134055-32087 | 4134055 | cuts | 0.0 | last meaningful line 0.0 h ago (4/4 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc14 | otc-654606-3871 | 654606 | macros_only_0 | 8.0 | last meaningful line 0.5 h ago (149/149 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_hgi_v7-4078148 | kv3_hgi_v7 | 2_4_floorplan_pdn | 5.4 | last meaningful line 0.0 h ago (505/505 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-kv3_pc_v1__cl4ea58a5c__r828e1c2a5-3529355 | kv3_pc_v1 | 4_1_cts | 5.6 | last meaningful line 0.1 h ago (6579/6579 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t1-636095 | ot_s81sl_leaf__t1 | generate_abstract | 11.3 | last meaningful line 0.1 h ago (78/78 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t25__cl431c660f-3676985 | ot_s81sl_leaf__t25 | 3_3_place_gp | 2.6 | overflow best 0.2876 last 0.2876 rows 94 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t39-583073 | ot_s81sl_leaf__t39 | 3_3_place_gp | 1.7 | overflow best 0.6889 last 0.6889 rows 19 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t66-3679347 | ot_s81sl_leaf__t66 | 3_3_place_gp | 2.6 | overflow best 0.3085 last 0.5753 rows 95 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-ot_s81sl_leaf__t9-580404 | ot_s81sl_leaf__t9 | 3_3_place_gp | 2.0 | overflow best 0.7123 last 0.7123 rows 17 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | dpkit-sle_su_c-3377851 | sle_su_c | 3_3_place_gp | 12.0 | overflow best 0.2984 last 0.3687 rows 902 | before-window best 0.3038, window best 0.2984 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | kvgrt-hg-xc_ay0 | kvgrt-hg-xc_ay0 | mem | 0.9 | last meaningful line 0.0 h ago (105/105 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-1632340-5264 | 1632340 | sqh_s2 | 0.5 | last meaningful line 0.3 h ago (3/3 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3445284-14559 | 3445284 | - | 0.0 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3815030-24931 | 3815030 | - | 5.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-3869605-14812 | 3869605 | - | 2.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | otc-4012040-10500 | 4012040 | s2close.queue | 13.4 | last meaningful line 13.3 h ago (22/22 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-cbf_q01_s2-62834528 | s2eco-cbf_q01_s2 | - | 0.9 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | prd-s2eco-dp_ot_s81sl_leaf__t60-1323552 | s2eco-dp_ot_s81sl_leaf__t60 | - | 1.3 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc8 | s81disp-eco-t44le | s81disp-eco-t44le | - | 0.8 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-1691565 | acl | - | 0.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | acl-177142 | acl | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-dpkit-ot_s81sl_leaf__t14-2311631-872088 | ap-render-dpkit-ot_s81sl_leaf__t14-2311631 | 4_1_cts | 0.7 | last meaningful line 0.3 h ago (8128/8128 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-otc-1602824-18279-2669763 | ap-render-otc-1602824-18279 | - | 6.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | ap-render-otc-3629459-28692-1227864 | ap-render-otc-3629459-28692 | - | 0.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | cfg7-a1358ce3dee926e7 | cfg7-a1358ce3dee926e7 | 94ca0f574ea557831fb8d3afeea175cf4a138c2cea6a876b5de2f8bc38ce919e | 0.0 | last meaningful line 0.0 h ago (7/7 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_hgi_v2__cl2862d491-2392711 | kv3_hgi_v2 | port_bind | 2.5 | last meaningful line 2.5 h ago (1/1 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-1117498 | kv3_pv_v12e | rtl_lint | 0.0 | last meaningful line 0.0 h ago (12/12 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-2783660 | kv3_pv_v12e | 3_3_place_gp | 1.7 | overflow best 0.5209 last 0.5209 rows 12 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-kv3_pv_v12e-346646 | kv3_pv_v12e | 3_1_place_gp_skip_io | 1.1 | overflow best 0.9932 last 0.9932 rows 1 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t12-3741532 | ot_s81sl_leaf__t12 | 6_1_fill | 11.3 | last meaningful line 0.3 h ago (31/31 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t14-2311631 | ot_s81sl_leaf__t14 | 4_1_cts | 9.7 | last meaningful line 0.3 h ago (8128/8128 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t33-1354351 | ot_s81sl_leaf__t33 | 1_2_yosys | 0.4 | last meaningful line 0.0 h ago (319/319 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t36-2504789 | ot_s81sl_leaf__t36 | 4_1_cts | 2.6 | last meaningful line 0.3 h ago (51/51 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t40__cl86ea32b3__sid5S-460017 | ot_s81sl_leaf__t40 | 3_3_place_gp | 1.0 | last meaningful line 0.3 h ago (96/96 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t41-2819616 | ot_s81sl_leaf__t41 | 3_3_place_gp | 1.7 | overflow best 0.1997 last 0.1997 rows 238 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t62-4114521 | ot_s81sl_leaf__t62 | 3_3_place_gp | 1.3 | overflow best 0.5537 last 0.5537 rows 11 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t73-2827559 | ot_s81sl_leaf__t73 | 3_4_place_resized | 1.7 | last meaningful line 0.2 h ago (39/39 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-ot_s81sl_leaf__t8-756424 | ot_s81sl_leaf__t8 | 3_1_place_gp_skip_io | 0.3 | overflow best 0.9564 last 0.9564 rows 2 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t1-116638 | svc_lo_dsdv_svc_rs__t1 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.2248 last 0.2989 rows 50 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t3-3697239 | svc_lo_dsdv_svc_rs__t3 | 3_5_place_dp | 4.4 | last meaningful line 0.2 h ago (42/42 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t5-3689048 | svc_lo_dsdv_svc_rs__t5 | 3_5_place_dp | 4.4 | last meaningful line 0.3 h ago (53/53 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t6-3680101 | svc_lo_dsdv_svc_rs__t6 | 3_5_place_dp | 4.4 | last meaningful line 0.1 h ago (76/76 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs__t7-116980 | svc_lo_dsdv_svc_rs__t7 | 3_1_place_gp_skip_io | 1.2 | overflow best 0.2226 last 0.3261 rows 52 | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | dpkit-svc_lo_dsdv_svc_rs_w__t1-3661808 | svc_lo_dsdv_svc_rs_w__t1 | 3_5_place_dp | 4.4 | last meaningful line 0.1 h ago (75/75 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | kvarea-hgt8-do-floorplan-1032788 | kvarea-hgt8-do-floorplan | 2_4_floorplan_pdn | 0.6 | last meaningful line 0.0 h ago (523/523 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-1816068-20462 | 1816068 | - | 0.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-3955661-6731 | 3955661 | - | 1.5 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | otc-4102199-31847 | 4102199 | - | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | prd-s2eco-dp_ot_s81sl_leaf__t40__cl86ea32b3-3567054 | s2eco-dp_ot_s81sl_leaf__t40 | - | 1.4 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| epyc9 | qcplace-lr-slw_hc3__clccfc3e6b__pv39aac7a1 | qcplace-lr-slw_hc3 | - | 1.2 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_C-1791456 | kv3_hub_C | 3_1_place_gp_skip_io | 9.7 | last meaningful line 0.2 h ago (39/39 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Ei-1823464 | kv3_hub_Ei | 3_5_place_dp | 9.7 | last meaningful line 1.5 h ago (129/129 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_hub_Wi-2002950 | kv3_hub_Wi | 3_4_place_resized | 9.6 | last meaningful line 1.3 h ago (696/696 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_io_cor-174707 | kv3_io_cor | 4_1_cts | 2.1 | last meaningful line 0.5 h ago (3591/3591 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-kv3_pc_v1__cl4ea58a5c__r877307f5d-2614796 | kv3_pc_v1 | 5_2_route | 11.0 | last meaningful line 0.2 h ago (150/150 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | dpkit-slw_fe_v1__clfe325744__cl08d14f0d-39349 | slw_fe_v1 | 4_1_cts | 8.6 | last meaningful line 0.5 h ago (135/135 lines) | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t15-4a7bb824 | s2eco-ot_s81sl_leaf__t15-4a7bb824 | - | 2.1 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
| intel2 | prd-s2eco-ot_s81sl_leaf__t16-f0da6982 | s2eco-ot_s81sl_leaf__t16-f0da6982 | - | 4.7 |  | PAUSED: paused by ot-fairshare (now or within 1 h) |  |
