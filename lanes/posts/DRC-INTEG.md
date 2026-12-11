# DRC-INTEG (2026-12-05) read-only measurement: recorded router DRC vs fresh drt::check_drc

## Findings
1. A signed record has fresh TWO-NET SHORTS: QC sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304, record c72dabec9742 (signed 12-02 00:55, ECO2 re-sign), recorded 0, fresh 1696 markers incl. 6 Short on M2.
   Each is a clock leaf wire vs a data net on the same M2 track. Confirmed independently of DRT from 6_final.def text (same y, overlapping x), e.g. y=11.385: clknet_leaf_16_clk_t127 x 137.853-139.221 covers net107931 138.681-138.717.
   Pairs (y um): 6.165 leaf_18_t7/net103568; 7.335 leaf_6_t33/net868; 11.385 leaf_16_t127/net107931, /net1706; 16.353 leaf_31_t33/.../_6271_; 16.389 leaf_27_t38/.../net62258.
   ECO2 log: 4772 buffers inserted, 15430 nets dirty, clock nets kept at pre-ECO FIXED wire, ECO DRT ends "violations = 0". The kit's 5_2_route.json holds the pre-ECO seed iteration list plus eco2__rerouted_nets. Cause of the shorts not established.
   DEF scan (M2 same-track wire/patch overlap only) of all 21 sle_hc0* records: only c72dabec9742 hits (6, same pairs). Older same-name records 32da6c3b, 658cfdbd, b8db4279 = 0 on that scan.
2. One net-vs-macro Short: S81 col_h9_r2__t1__clce45cab5__pvdc7d4221 (f13fab10ae67), M4, 46x2 nm, net145045 into the obstruction of macro u_bound.u_u_s13 (ot_s81_cfg7_seq_bfp) beside its own pin q4[36]. Three net-vs-macro Metal Spacing (r19 HEAD lep_pair, r24 QC tt_ctlm, r29 QC coll_n), M4.
3. Two-net Metal Spacing: 0. 
4. 39 of 40 records have >=1 fresh marker (recorded 0 on all 40). The clean one: KV kv_cland_w65_ew_43b80.

## Totals, 40 random records (calibration cfg7_seq_bfp excluded: recorded 0, fresh 20, reproduces the known figure)
| die | n | recorded | fresh | records >0 | median | max | line-end 1-net | MetalSp 1-net | MinW/RectOnly 1-net | CornerSp 2-net | EOL 2-net | inst+net (non-short) | MetalSp 2-net | Short 2-net | Short inst-net |
|---|--|--|--|--|--|--|--|--|--|--|--|--|--|--|--|
| S81 |10|0|3335|10|333|808|2239|452|96|429|114|4|0|0|1|
| HEAD|10|0|4039|10|275|1823|2506|613|136|631|145|8|0|0|0|
| QC  |10|0|6286|10|582|1696|4181|907|160|851|178|3|0|6|0|
| KV  |10|0|2500|9|218|587|1660|363|71|327|64|15|0|0|0|
| all |40|0|16160|39|275|1823|10586|2335|463|2238|501|30|0|6|1|

Fractions of 16160: single-net line-end (EolKeepOut 9086 = 56.2%, SpacingEndOfLine 1485 = 9.2%, Corner 15 = 0.1%) = 65.5%; single-net Metal Spacing 14.4%; single-net MinWidth/RectOnly 2.9%;
two-net Corner Spacing 13.8%; two-net EolKeepOut 3.1%; net+instance 0.2%; two-net Short 0.04%; two-net Metal Spacing 0.
NOTE: Corner Spacing almost always names TWO different nets (2238 two-net vs 15 one-net). No record is single-net line-end only; 38 of 40 have a marker naming two nets.

| die / kind | n | fresh | median | max |
|--|--|--|--|--|
| S81 tile | 5 | 2088 | 456 | 808 |
| S81 core | 5 | 1247 | 162 | 471 |
| HEAD tile | 5 | 652 | 39 | 348 |
| HEAD core | 5 | 3387 | 483 | 1823 |
| QC tile | 5 | 4832 | 962 | 1696 |
| QC core | 5 | 1454 | 148 | 708 |
| KV tile | 5 | 884 | 76 | 555 |
| KV core | 5 | 1616 | 316 | 587 |

## Per record by family (recorded is 0 everywhere; fresh count)
- S81: dsdv_gunit_l1f_ba1_gf5bias [1faf4280] 241; col_h9_r2__t1 [f13fab10] 808; dsdv_bksel_q_vC [e17dcff8] 577; ot_v41_rom_elem_q_qxpq_w10_gb_hw_vB [1262e392] 456; slice_station__t20 [f8df4d5a] 6; dsfd_su_t_rxsf [74a3ba10] 144; dsdv_bksel_q [3d28aa7c] 471; dsfd_node_LLfd [d9a1b931] 45; ot_hdc_v41x_attn_tr_x_xoff0__h8_1119 [20413e5c] 162; dsfd_coll_lane_w_safe8_ntf [3ef06367] 425
- HEAD: ot_s81hd_spn_eshim_rx [9076458a] 32; hd_host_e [6c7fe603] 228; hd_tile_htr_eco1124 [63c5115a] 348; hd_turn_a [169e5f15] 39; hd_spn_eshim_tx [ce74cd10] 5; ot_s81_kp4_dchn [7904569f] 1823; ot_s81hd_lep_pair [fab55ca6] 297; ot_s81hd_lep_pair [68e0bd3c] 483; ot_s81hd_he_epc [] 253; ot_s81hd_lep_pair [af825197] 531
- QC: sle_stm_v2 [8d66d58f] 962; slw_st_b_v1 [f4667b70] 1001; coll_ftm [e340368f] 217; sle_hc0 [c72dabec] 1696; tt_ctlm [aafa80eb] 956; qc_cland_w515_n_d8_rsf_codex [c0ffb5d3] 85; qfd_dv_s8x_btab [7c72774c] 57; coll_ftm [] 708; qfd_tile_nk_a0c [f73e270e] 456; coll_n [79cc689f] 148
- KV: kv_cland_w65_ew_43b80 [847f007e] 0; ot_nhb_zh [281bb3b8] 555; kv3_phy [ff41186f] 76; kv_cland_w175_ew_50ae4 [b991448c] 10; kv3_sys_SD_v1_part [a4b1e37c] 243; qkd_astk_ex_s [2e4bf427] 316; qkd_hr_core_queue [b2a3746f] 193; kv_dly_w165_d51_8f1b0 [] 13; qkd_hr_core_order [091fe46b] 507; qkd_kvs_pcc_h_head_p [28fe70dd] 587

## Method and limits
- 40 records, 10 per die (5 t + 5 c/core, family round-robin, seed 1205), all present in the AGIdock INDEX; ODB = rtx-pro copy (INDEX sha256 re-verified on 4 of them only). openroad/orfs:asap7lock, read_db + drt::check_drc, 8 threads, 48 GB, via ot-run on epyc7/8/9/10/13. All 41 loaded; 0 failed.
- Excluded BEFORE sampling: ODB > 2 GB 218 (S81 203, KV 6, HEAD 5, QC 4: my time cap, so large S81 tiles are under-represented; a 1.9 GB tile took ~50 min); SHA differs from record 3; NO-DB 3; empty/missing ODB 3; no signoff.json DRC field 10.
- recorded source: 5_2_route.json 35, 5_route_drc.rpt 3, record:drc 2.
- Marker counts are DRT markers, not unique physical sites. Kit-image identity per record was not checked (one image used for all).
- Not done: full-store scan; check_drc on sle_hc0 siblings (DEF M2 scan only); M3+ short scan; root cause; merged-GDS/other checker confirmation; no gate change proposed; nothing signed altered.
- Files: epyc9:/srv/opentallas-scratch2/claude/DRC-INTEG/ (DRC-INTEG.tsv, summary.txt, chk_reports.tgz, sle_hc0_m2scan.tsv, m2scan.py). All live hosts' scratch2 were already >90% full; only ~0.3 MB written.
