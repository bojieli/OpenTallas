# FLEET -> owners, REVIEW-R22 lists (2026-12-08 01:10). Stop only your own jobs, by exact unit or container name, with --who; queue the replacement first.

## DIE-ASSEMBLY
memory items (REVIEW-R22 section 4) (1): epyc7 / epyc8 DIE-S1-OTHERS cktest2 t14_12 16.7, s81_site_14 17.4 GB: trial on the clock tree being replaced

## DIE-QC
memory items (REVIEW-R22 section 4) (1): epyc9 qc2 tile route t2_16 9.8 GB: probe on the old tree; confirm it is wanted

## HEAD-BLOCK
unrecorded routed database (1): HEAD hd_lep0N
memory items (REVIEW-R22 section 4) (1): two builds of hd_lep0N (stop the fallback once the original is recorded)

## KV
dead (33): KV kv3_hg_v1p4 [AFTER-PLACE-NO-ERROR-LINE]; KV kv3_hg_v1p5 [AFTER-CTS-NO-ERROR-LINE]; KV kv3_hg_v3 [AFTER-CTS-NO-ERROR-LINE]; KV kv3_pv [KIT-PREFLIGHT-FAIL]; KV kv3_pv_v1 [KIT-INPUT-OR-SNAPSHOT-MISSING]; KV kv3_pv_v12 [KIT-DIR-GONE-CANCELLED]; KV kv3_pv_v1e [KIT-PREFLIGHT-FAIL]; KV kv3_pv_v1n [AFTER-CTS-NO-ERROR-LINE]; KV kv3_pv_v2 [KIT-DIR-GONE-CANCELLED]; KV kv3_pv_v2e [KIT-DIR-GONE-FAIL]; KV kv3_pv_v2n [KIT-DIR-GONE-CANCELLED]; KV kv3_pv_v2ne [AFTER-NONE-NO-ERROR-LINE]; KV kv3_pv_v3 [KIT-PREFLIGHT-FAIL]; KV kv3_pv_v3e [KIT-PREFLIGHT-FAIL]; KV kv3_pv_v3n [KIT-DIR-GONE-CANCELLED]; KV kv3_pv_v3ne [KIT-PREFLIGHT-FAIL]; KV kv3_pv_v4 [AFTER-CTS-NO-ERROR-LINE]; KV kv3_pv_v4e [KIT-PREFLIGHT-FAIL]; KV kv3_pv_v4n [AFTER-FLOORPLAN-MISSING-INPUT-FILE]; KV kv3_pv_v4ne [KIT-DIR-GONE-CANCELLED]; KV kv3_pv_v5 [KIT-DIR-GONE-FAIL]; KV kv3_pv_v5e [KIT-INPUT-OR-SNAPSHOT-MISSING]; KV kv3_pv_v5n [KIT-PREFLIGHT-FAIL]; KV kv3_pv_v5ne [KIT-DIR-GONE-CANCELLED]; KV kv3_pv_v6 [KIT-DIR-GONE-CANCELLED]; KV kv3_pv_v6e [KIT-PREFLIGHT-FAIL]; KV kv3_pv_v6n [KIT-DIR-GONE-CANCELLED]; KV kv3_pv_v6ne [KIT-DIR-GONE-CANCELLED]; KV kv3_pv_v7 [KIT-PREFLIGHT-FAIL]; KV kv3_pv_v7e [KIT-DIR-GONE-CANCELLED]; KV kv3_pv_v8 [KIT-DIR-GONE-CANCELLED]; KV kv3_pv_v8e [KIT-PREFLIGHT-FAIL]; KV kv3_pve [KIT-PREFLIGHT-FAIL]
memory items (REVIEW-R22 section 4) (3): epyc8 KV-DISPATCH/eco kv3_hgi_v8 ECO 52.0 GB paused; intel2 KV-DISPATCH/s14r kv3_io_cor 27.9, kv3_hub_Ei 9.8 (+ review 4.2) GB: rebuilds of signed units (kv3_hub_Ei is now held for a pin short: keep it if it is the fix); two builds: kv3_hub_Wo, kv3_pv_v12e

## KV-PC
dead (2): KV kv3_pc_v1__cl7f648944__r87bd89c1f [AFTER-CTS-NO-ERROR-LINE]; KV kv3_pc_v1__cl7f648944__r8c6505067 [AFTER-CTS-NO-ERROR-LINE]
memory items (REVIEW-R22 section 4) (1): open units with two builds: two kv3_pc units (keep the leader)

## QC
dead (2): QC sle_fw_v2__cl69f5e854 [KIT-DIR-GONE-CANCELLED]; QC slw_fw_v1__clf51c11d8__cl592e3d37 [KIT-DIR-GONE-CANCELLED]
unrecorded routed database (2): QC sle_fw_v3; QC slw_su_c__cl19bb38ef

## S81-BLOCKS
dead (6): S81 ot_s81sl_kv_leaf__t2 [AFTER-NONE-NO-ERROR-LINE]; S81 ot_s81sl_leaf__t13 [AFTER-CTS-NO-ERROR-LINE]; S81 ot_s81sl_leaf__t21 [AFTER-CTS-NO-ERROR-LINE]; S81 ot_s81sl_leaf__t45 [TOOL-ERROR-PLACE]; S81 ot_s81sl_leaf__t52 [AFTER-CTS-NO-ERROR-LINE]; S81 ot_s81sl_leaf__t69 [AFTER-GRT-NO-ERROR-LINE]
unrecorded routed database (6): S81 ot_s81sl_kv_leaf__t4; S81 ot_s81sl_leaf__t10; S81 ot_s81sl_leaf__t11; S81 ot_s81sl_leaf__t34; S81 ot_s81sl_leaf__t35; S81 ot_s81sl_leaf__t54__cl501e5681
memory items (REVIEW-R22 section 4) (2): epyc8 S81-DISPATCH/eco_t11hc 37.9 GB paused (S81-LEAF-ERR repairs the same t11); open units with two builds: leaf t17 / t55 / t53 (keep the leader)

## S81-COLUMNS
dead (9): S81 col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97 [AFTER-CTS-NO-ERROR-LINE]; S81 col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f [KIT-DIR-GONE-FAIL]; S81 col_h10_r0_p4__t1__pv5b623e07 [AFTER-NONE-NO-ERROR-LINE]; S81 col_h10_r0_p4__t1__pvc9270d09 [AFTER-PLACE-NO-ERROR-LINE]; S81 col_h10_r0_p4__t1__pvd11cc58b [AFTER-PLACE-NO-ERROR-LINE]; S81 col_h9_r0_p2__t1__cl0045af7b__pva2793873 [AFTER-GRT-NO-ERROR-LINE]; S81 col_h9_r0_p2__t1__cl0045af7b__pve183b536 [AFTER-GRT-NO-ERROR-LINE]; S81 col_h9_r0_p3__t1__cl31d0dc4b [AFTER-CTS-NO-ERROR-LINE]; S81 col_h9_r0_p5__t1__pvc1b82625 [AFTER-CTS-NO-ERROR-LINE]
unrecorded routed database (2): S81 col_h10_r1__t1__cl95b37463__pve28d14fa; S81 col_h9_r0_p3__t1__cl8ce97bcb__pvcd8810ba
memory items (REVIEW-R22 section 4) (3): epyc8 COL-CREDIT/eco_cd8810ba 22.5 GB paused: third build path of a routed database without a record; intel2 ot-jobs col_h9_r2 pvfef7c177 route 24.9 GB paused: unit has stage 1; about 63 column routes without the PRL rule give stage 1 only (not a stop request)

## S81-DSDV
dead (12): S81 dsdv_slice_c1x_C__t10 [AFTER-CTS-NO-ERROR-LINE]; S81 dsdv_slice_c1x_C__t3 [AFTER-CTS-NO-ERROR-LINE]; S81 dsdv_slice_c1x_C__t4 [AFTER-CTS-NO-ERROR-LINE]; S81 dsdv_slice_c1x_C__t5 [AFTER-PLACE-NO-ERROR-LINE]; S81 dsdv_slice_c1x_C__t6 [AFTER-PLACE-TERMINATED-STOPPED]; S81 dsdv_slice_c1x_C__t7 [AFTER-PLACE-TERMINATED-STOPPED]; S81 dsdv_slice_c1x_C__t8 [AFTER-PLACE-TERMINATED-STOPPED]; S81 dsdv_slice_c3x_C__t1 [AFTER-PLACE-NO-ERROR-LINE]; S81 dsdv_slice_kv512_C__t1 [AFTER-CTS-NO-ERROR-LINE]; S81 dsdv_slice_lepe_mu_C__t1 [AFTER-PLACE-TERMINATED-STOPPED]; S81 dsdv_slice_lepe_nh_mus_C__t1 [AFTER-CTS-NO-ERROR-LINE]; S81 dsdv_slice_lepw_mu_C__t1 [AFTER-CTS-NO-ERROR-LINE]
unrecorded routed database (1): S81 dsdv_slice_lepw_mus_LP__t2

## S81-LEAF-ERR
memory items (REVIEW-R22 section 4) (1): epyc8 S81-DISPATCH/eco_t11hc 37.9 GB: second repair of your t11; agree with S81-BLOCKS which one stops

## S81-SVC
dead (1): S81 svc_hi_dsdv_svc_pvso_entry__t1_rs [AFTER-FLOORPLAN-NO-ERROR-LINE]
memory items (REVIEW-R22 section 4) (1): open units with two builds: svc x3 (keep the leader)

## SIGN-QC-HEAD
memory items (REVIEW-R22 section 4) (1): epyc8 ATTEND cbn_q00__cldbcda913 private build 67.1 GB: unit has stage 1; say if this is the sign-off fix route

## STACK-TOOLS
memory items (REVIEW-R22 section 4) (1): epyc13 LAYERS2 ladder lep0N kitM11 18.3 GB paused: finished test
