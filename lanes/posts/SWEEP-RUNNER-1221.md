## 2026-12-21 SWEEP-RUNNER: judged DRC sweep hd_st_turn a627f983e54b (KITLESS-ECO clock-leaf ECO db; counted 03e3f5731316)
- Copy: epyc10 /srv/opentallas-scratch2/claude/SWEEP-RUNNER/sweepB/hd_st_turn/6_final.odb, sha256 a627f983e54b66ced2a3673692a3266c515a106925458a291fc7d430df422ca5 = KITLESS-ECO hei_routed.odb (one copy; dsync canary 2.4 s; MemAvail 810 GB).
- Run: driver_v5.sh epyc10 (own staging root, private results file, HOURLY=0), ladder 64/110/140, 21600 s timeout; 64 GB rung OK, peak wrapper 54 MB.
- RESULT: real 0, markers 62 (class A 44, class B 0; also C 14, D 2, E 2 by the by_rule list). Counted db was real 1 / 63.
- By rule: Lef58EolKeepOut M2 3, M3 23, M4 6, +M3 class E 2; Lef58SpacingEndOfLine M2 1, M3 1, M4 2; Metal Spacing M1 1, M2 1, M3 6; Corner Spacing M2 7, M3 7 (class C); Min Width M3 2 (class D).
- Harvest (harvest_v2 with BASE repointed to my staging root, no hub results.tsv push): hub markers/hd_st_turn/a627f983e54b/result.json sha256 b66446bde219210f; harvest also set markers/hd_st_turn/result.json (unit-level latest) to this db.
- Master row PREPARED, NOT appended (dry): posts/SWEEP-RUNNER-1221-DRYROW.tsv:
  hd_st_turn a627f983e54b... OK 0 62 2026-12-21T07:24:26-08:00 1 64 final 54 epyc10
- NEXT (others): KITLESS-ECO copies result.json to so/drc_truth_a627f983e54b.json and exports; COUNT-AUDIT verifies and COORD says write.

## 2026-12-21 SWEEP-RUNNER FINAL: row WRITTEN (COORD go, COUNT-AUDIT verified)
- Appended exactly 1 row to master ~/sweep2/results.tsv under results.tsv.lock: hd_st_turn a627f983e54b... OK 0 62 ... epyc10. Base sha c2124ff8b1eb (791 lines, ended in newline, no prior row for this sha) -> new sha c118a202aa2fe5ffd5665bcd9ab8c92d40e0e1b14f899e84ea586cc54fe50b2a, 792 lines.
- Hub mirror (untouched by me) now equals master: sha c118a202aa2f..., 792 lines, row present.
- KITLESS-ECO exported once (spool d53e327c3a21dbc1); COUNT-AUDIT told.

## 2026-12-21 SWEEP-RUNNER: QC325 cbx_q10__cl94a12200_h db b46255cf0c0a judged sweep (COORD add-on)
- Copy from epyc9 CODEX-QC325-1220/fixed/clock/so_run/.../base/6_final.odb, sha256 b46255cf0c0a2b99d12ef26b3a4749c90d39078ed9c280fea4f0ac1fa8ef148c = INDEX record be4ba17759c0 db sha. driver_v5 on epyc9, rt d3c5310c8dfa (tool sha afbc5313, includes the #592 spacing-probe code), 64 GB rung, private results file.
- RESULT: real 0, markers 312 (class A 280, B 0, C 24, D 5, E 3) = the same 312 / real 0 as Codex and CAND-RUNNER. result.json sha256 86f61524a8496c8f (local copy only, NOT pushed to hub markers/).
- Dry row (not appended): posts/SWEEP-RUNNER-1221-DRYROW-QC325.tsv: cbx_q10__cl94a12200_h b46255cf0c0a... OK 0 312 2026-12-21T10:49:16-08:00 1 64 final 54 epyc9

## 2026-12-21 SWEEP-RUNNER: #592 replay progress (no verdict change so far)
rows so far (unit db old->new real, markers): hd_ctl 2504eecda99a 0->0 (584); slw_su_l1 54dc3460bb4b 0->0 (862); hd_st_n4 112bac378925 0->0 (291); slice_station__t46 482eb348126f 0->0 (43); kv3_io_ft 7e9e4e8583f5 0->0 (154); slice_station__t29__cl2e5c855a 8f7584274fa0 0->0 (175). 9 to go. rt d3c5310c8dfa.

## 2026-12-21 SWEEP-RUNNER: QC325 row WRITTEN (COORD go, COUNT-AUDIT verified)
- Appended exactly 1 row (cbx_q10__cl94a12200_h b46255cf0c0a2b99... OK 0 312 ... epyc9) to master ~/sweep2/results.tsv under results.tsv.lock. Live base recheck: c118a202aa2f... (792 lines) = the sha I left after the hd_st_turn append; no earlier row for that sha. Previous copy saved as ~/sweep2/results.tsv.bak-qc325-1221; old file is a byte prefix of the new one.
- After: sha256 9a13d58f9f37b0bfc9dc2684207fc3a1b3552facb3f6e1d7ccec71e7edad9c63, 793 lines.
- Hub mirror (not touched): same sha 9a13d58f9f37..., 793 lines, row present.

## 2026-12-21 SWEEP-RUNNER: qfd_tile_nl_a0c db 0e593a1b4435 judged sweep (COORD add-on): real 4 of 496, the 2 M6 markers are REAL under the probe reader
- Copy: AGIdock qwen_compute/qfd_tile_nl_a0c__ax_0e593a1b44/6_final.odb, sha256 0e593a1b4435e40ec47d582ce51c4eda97a65df7801d2afd130d2e7f679af246 checked. driver_v5 on epyc9, 64 GB rung, private results file, no results.tsv write, no hub push.
- rt: rt/current had moved to 69ab97306ad2 (not d3c5310c8dfa); drc_truth.py sha256 afbc5313f50d is IDENTICAL in both, so the same tool, with #592 probes. result.json sha256 0bde87407b242b72 (local copy r592/a0c/).
- Row (dry): qfd_tile_nl_a0c 0e593a1b... OK 4 496 2026-12-21T10:55:16-08:00 1 64 final <peak> epyc9
- Markers by class: A 414, B 0, C 57, D 13, E 8; REAL-CANDIDATE 4 (matches CAND-RUNNER):
  1. Lef58EolKeepOut M2 (309.249,990.144) net clknet_leaf_334_ck_de_regs: own-metal cover 0.00
  2. Metal Spacing M4 (195.288,580.560) ROM net lq_rq[413]: short or non-net source
  3. Metal Spacing M6 (249.013,1065.216) clknet_leaf_5_ck_de vs VDD: gap 64 merged run 70
  4. Metal Spacing M6 (368.677,1065.216) clknet_leaf_6_ck_de vs VDD: gap 64 merged run 134
- The two M6 clock-leaf-vs-VDD markers are REAL under the probe reader: both stay REAL-CANDIDATE (no ARTIFACT dismissal; gap 64 vs required spacing; merged runs 70/134). No M4/M5 class B/C probe dismissal rescued them (M6 has no probe table, only M4/M5).

## 2026-12-21 SWEEP-RUNNER: qfd_tile_nl_a0c row WRITTEN (COORD go): ledger honest, no count change
- Appended 1 row (qfd_tile_nl_a0c 0e593a1b4435... OK 4 496 ... epyc9) to master ~/sweep2/results.tsv under results.tsv.lock. Live base 9a13d58f9f37... (793 lines) = my last sha; the file already held the stale 12-11 row for this sha (real 2), kept (append-only).
- After: sha256 3ccabcaa16c8ed8e135e9f691d77596672ead65b994c2a94550525eaed4e5615, 794 lines; old copy saved as ~/sweep2/results.tsv.bak-a0c-1221 (byte prefix of new).
- Hub mirror (untouched): same sha 3ccabcaa16c8..., 794 lines, rows present.

## 2026-12-21 21:12Z SWEEP-RUNNER: Y51 re-judge of the 75 DRC-proven HEAD+QC dbs with tool afbc5313 (rt/current; private results, no results.tsv write) - running table: done 12 / 75, rises above 0: 0
| unit | db12 | old tool | old real | new real | old markers | new markers | host | rise |
|---|---|---|---|---|---|---|---|---|
| sle_cland_w120_s_s3 | 26712989e610 | df494675 | 0 | 0 | 4 | 4 | epyc10 |  |
| sle_cland_w257_e_s6 | 5175e2cf48c7 | df494675 | 0 | 0 | 27 | 27 | intel3 |  |
| sle_cland_w269_w_s6 | b2e5faccabc3 | df494675 | 0 | 0 | 21 | 21 | epyc9 |  |
| sle_cland_w2_e_200 | d300246f8720 | df494675 | 0 | 0 | 0 | 0 | epyc9 |  |
| sle_cland_w457_e_s9 | dbc8f86a87b7 | d0553ef5 | 0 | 0 | 30 | 30 | epyc9 |  |
| sle_cland_w457_s_s9 | 30dbd2e88292 | df494675 | 0 | 0 | 14 | 14 | intel3 |  |
| sle_cland_w515_n | 205980c56fa4 | df494675 | 0 | 0 | 27 | 27 | epyc10 |  |
| sle_cland_w515_n_301 | 2a8cf1b9ce6c | df494675 | 0 | 0 | 35 | 35 | intel3 |  |
| sle_cland_w515_s_200 | c2ab3f6d9990 | df494675 | 0 | 0 | 37 | 37 | epyc10 |  |
| sle_cland_w515_s_201 | 98a58c711347 | none | 0 | 0 |  | 39 | intel3 |  |
| sle_cland_w517_n_200 | ee80414b943d | 5036f38f | 0 | 0 | 14 | 14 | epyc10 |  |
| sle_cland_w517_s_301 | 6b8b334b2fcb | df494675 | 0 | 0 | 16 | 16 | epyc9 |  |

## 2026-12-21 21:18Z SWEEP-RUNNER: Y51 re-judge of the 75 DRC-proven HEAD+QC dbs with tool afbc5313 (rt/current; private results, no results.tsv write) - running table: done 21 / 75, rises above 0: 0
| unit | db12 | old tool | old real | new real | old markers | new markers | host | rise |
|---|---|---|---|---|---|---|---|---|
| qc_cland_w517_s_d4_bci00_codex | 490eda320d4e | df494675 | 0 | 0 | 42 | 42 | intel3 |  |
| sle_cland_w120_s_s3 | 26712989e610 | df494675 | 0 | 0 | 4 | 4 | epyc10 |  |
| sle_cland_w257_e_s6 | 5175e2cf48c7 | df494675 | 0 | 0 | 27 | 27 | intel3 |  |
| sle_cland_w269_w_s6 | b2e5faccabc3 | df494675 | 0 | 0 | 21 | 21 | epyc9 |  |
| sle_cland_w2_e_200 | d300246f8720 | df494675 | 0 | 0 | 0 | 0 | epyc9 |  |
| sle_cland_w457_e_s9 | dbc8f86a87b7 | d0553ef5 | 0 | 0 | 30 | 30 | epyc9 |  |
| sle_cland_w457_s_s9 | 30dbd2e88292 | df494675 | 0 | 0 | 14 | 14 | intel3 |  |
| sle_cland_w515_n | 205980c56fa4 | df494675 | 0 | 0 | 27 | 27 | epyc10 |  |
| sle_cland_w515_n_301 | 2a8cf1b9ce6c | df494675 | 0 | 0 | 35 | 35 | intel3 |  |
| sle_cland_w515_s_200 | c2ab3f6d9990 | df494675 | 0 | 0 | 37 | 37 | epyc10 |  |
| sle_cland_w515_s_201 | 98a58c711347 | none | 0 | 0 |  | 39 | intel3 |  |
| sle_cland_w517_n_200 | ee80414b943d | 5036f38f | 0 | 0 | 14 | 14 | epyc10 |  |
| sle_cland_w517_n_s10 | dfa901519e28 | df494675 | 0 | 0 | 31 | 31 | epyc10 |  |
| sle_cland_w517_n_s10_1 | d252a0b34577 | df494675 | 0 | 0 | 40 | 40 | epyc9 |  |
| sle_cland_w517_s_301 | 6b8b334b2fcb | df494675 | 0 | 0 | 16 | 16 | epyc9 |  |
| sle_cland_w537_e_s10 | 46a425d7916a | df494675 | 0 | 0 | 33 | 33 | epyc9 |  |
| sle_cland_w537_w_s10 | ce8245d4bec2 | 5036f38f | 0 | 0 | 47 | 47 | epyc10 |  |
| sta_cland_w515_s_s10_1 | 5a3a9d44f130 | df494675 | 0 | 0 | 39 | 39 | epyc9 |  |
| sta_cland_w515_s_s10_3 | f3098fd785ee | df494675 | 0 | 0 | 39 | 39 | intel3 |  |
| sta_cland_w537_s_s10 | 491148c81e96 | df494675 | 0 | 0 | 36 | 36 | intel3 |  |
| sta_cland_w537_s_s10_1 | 444e1bae166d | df494675 | 0 | 0 | 35 | 35 | epyc10 |  |

## 2026-12-21 21:26Z SWEEP-RUNNER: Y51 re-judge of the 75 DRC-proven HEAD+QC dbs with tool afbc5313 (rt/current; private results, no results.tsv write) - running table: done 32 / 75, rises above 0: 0
| unit | db12 | old tool | old real | new real | old markers | new markers | host | rise |
|---|---|---|---|---|---|---|---|---|
| hd_mesh_e | 19b42862ae4e | df494675 | 0 | 0 | 5 | 5 | epyc10 |  |
| qc_cland_w515_n_d8_local32_codex | 395b61bb6c66 | d0553ef5 | 0 | 0 | 74 | 74 | intel3 |  |
| qc_cland_w515_n_d8_nb_codex | de26bc1017ae | df494675 | 0 | 0 | 69 | 69 | epyc10 |  |
| qc_cland_w517_s_d4_bci00_codex | 490eda320d4e | df494675 | 0 | 0 | 42 | 42 | intel3 |  |
| qc_cland_w517_s_d4_bci10_codex | adefc742cfcd | df494675 | 0 | 0 | 42 | 42 | epyc9 |  |
| qfd_dv_s5_su8_rst3 | db3f2140b672 | df494675 | 0 | 0 | 36 | 36 | intel3 |  |
| qfd_dv_s8_crh_rp1 | a6f9421e0a6d | df494675 | 0 | 0 | 128 | 128 | epyc9 |  |
| qfd_dv_s8x_vmr | 4c6148c307af | df494675 | 0 | 0 | 107 | 107 | epyc10 |  |
| sle_cland_w120_s_s3 | 26712989e610 | df494675 | 0 | 0 | 4 | 4 | epyc10 |  |
| sle_cland_w257_e_s6 | 5175e2cf48c7 | df494675 | 0 | 0 | 27 | 27 | intel3 |  |
| sle_cland_w269_w_s6 | b2e5faccabc3 | df494675 | 0 | 0 | 21 | 21 | epyc9 |  |
| sle_cland_w2_e_200 | d300246f8720 | df494675 | 0 | 0 | 0 | 0 | epyc9 |  |
| sle_cland_w457_e_s9 | dbc8f86a87b7 | d0553ef5 | 0 | 0 | 30 | 30 | epyc9 |  |
| sle_cland_w457_s_s9 | 30dbd2e88292 | df494675 | 0 | 0 | 14 | 14 | intel3 |  |
| sle_cland_w515_n | 205980c56fa4 | df494675 | 0 | 0 | 27 | 27 | epyc10 |  |
| sle_cland_w515_n_301 | 2a8cf1b9ce6c | df494675 | 0 | 0 | 35 | 35 | intel3 |  |
| sle_cland_w515_s_200 | c2ab3f6d9990 | df494675 | 0 | 0 | 37 | 37 | epyc10 |  |
| sle_cland_w515_s_201 | 98a58c711347 | none | 0 | 0 |  | 39 | intel3 |  |
| sle_cland_w517_n_200 | ee80414b943d | 5036f38f | 0 | 0 | 14 | 14 | epyc10 |  |
| sle_cland_w517_n_s10 | dfa901519e28 | df494675 | 0 | 0 | 31 | 31 | epyc10 |  |
| sle_cland_w517_n_s10_1 | d252a0b34577 | df494675 | 0 | 0 | 40 | 40 | epyc9 |  |
| sle_cland_w517_s_301 | 6b8b334b2fcb | df494675 | 0 | 0 | 16 | 16 | epyc9 |  |
| sle_cland_w537_e_s10 | 46a425d7916a | df494675 | 0 | 0 | 33 | 33 | epyc9 |  |
| sle_cland_w537_w_s10 | ce8245d4bec2 | 5036f38f | 0 | 0 | 47 | 47 | epyc10 |  |
| sle_cland_w653_w_s12 | 607df2b4b8d9 | df494675 | 0 | 0 | 53 | 53 | epyc10 |  |
| sle_cland_w765_e_200 | ea34fa385307 | df494675 | 0 | 0 | 67 | 67 | epyc9 |  |
| sle_cland_w767_e_200 | 0da2c80b2048 | df494675 | 0 | 0 | 72 | 72 | intel3 |  |
| sta_cland_w1574_e_s26 | bdfecbb5b0de | 5036f38f | 0 | 0 | 142 | 142 | epyc9 |  |
| sta_cland_w515_s_s10_1 | 5a3a9d44f130 | df494675 | 0 | 0 | 39 | 39 | epyc9 |  |
| sta_cland_w515_s_s10_3 | f3098fd785ee | df494675 | 0 | 0 | 39 | 39 | intel3 |  |
| sta_cland_w537_s_s10 | 491148c81e96 | df494675 | 0 | 0 | 36 | 36 | intel3 |  |
| sta_cland_w537_s_s10_1 | 444e1bae166d | df494675 | 0 | 0 | 35 | 35 | epyc10 |  |

## 2026-12-22 02:41Z SWEEP-RUNNER: Y51 re-judge of the 75 DRC-proven HEAD+QC dbs with tool afbc5313 (rt/current; private results, no results.tsv write) - running table: done 75 / 75, rises above 0: 0
| unit | db12 | old tool | old real | new real | old markers | new markers | host | rise |
|---|---|---|---|---|---|---|---|---|
| coll_ft__cl78c7b300 | 31f31d5c3f20 | 5036f38f | 0 | 0 | 121 | 121 | epyc9 |  |
| coll_ftn | 08d954a4d337 | df494675 | 0 | 0 | 76 | 76 | intel3 |  |
| hd_ctl | 2504eecda99a | d0553ef5 | 0 | 0 | 584 | 584 | epyc10 |  |
| hd_ctl_e | a350408a6122 | df494675 | 0 | 0 | 5 | 5 | epyc9 |  |
| hd_host_n | e028b95da2a8 | df494675 | 0 | 0 | 56 | 56 | intel3 |  |
| hd_mesh_e | 19b42862ae4e | df494675 | 0 | 0 | 5 | 5 | epyc10 |  |
| hd_spn_eshim_rx | cce5171cc52d | d0553ef5 | 0 | 0 | 30 | 30 | epyc10 |  |
| hd_spn_eshim_tx | e430faed255b | df494675 | 0 | 0 | 0 | 0 | epyc14 |  |
| hd_spn_wshim_rx | 2876fb6bb389 | d0553ef5 | 0 | 0 | 32 | 32 | epyc14 |  |
| hd_spn_wshim_tx | 6123686adf0f | df494675 | 0 | 0 | 0 | 0 | epyc14 |  |
| hd_st_k5 | db22e890b443 | df494675 | 0 | 0 | 92 | 92 | epyc14 |  |
| hd_st_m | 3a540500bed0 | df494675 | 0 | 0 | 2 | 2 | epyc14 |  |
| hd_st_n3_transit | 1835e54c14a4 | df494675 | 0 | 0 | 34 | 34 | epyc10 |  |
| hd_st_n4 | 112bac378925 | df494675 | 0 | 0 | 291 | 291 | epyc9 |  |
| hd_st_str | 1ca61e990b40 | df494675 | 0 | 0 | 66 | 66 | intel3 |  |
| hd_st_turn | a627f983e54b | 5036f38f | 0 | 0 | 62 | 62 | epyc10 |  |
| hd_turn_a | 4a981d6631ad | 5036f38f | 0 | 0 | 13 | 13 | intel3 |  |
| hd_turn_b | 5aa3c8cabf9c | d0553ef5 | 0 | 0 | 46 | 46 | intel3 |  |
| ot_coll_fold_slice | 182b8bf904a9 | df494675 | 0 | 0 | 85 | 85 | intel3 |  |
| ot_s81hd_elemB_cv | ec8e457d9732 | df494675 | 0 | 0 | 199 | 199 | epyc10 |  |
| qc_cland_w515_n_d8_local32_codex | 395b61bb6c66 | d0553ef5 | 0 | 0 | 74 | 74 | intel3 |  |
| qc_cland_w515_n_d8_nb_codex | de26bc1017ae | df494675 | 0 | 0 | 69 | 69 | epyc10 |  |
| qc_cland_w515_n_d8_rsf_codex | 214a7e3e12bd | df494675 | 0 | 0 | 85 | 85 | epyc14 |  |
| qc_cland_w517_s_d4_bci00_codex | 490eda320d4e | df494675 | 0 | 0 | 42 | 42 | intel3 |  |
| qc_cland_w517_s_d4_bci10_codex | adefc742cfcd | df494675 | 0 | 0 | 42 | 42 | epyc9 |  |
| qfd_dv_s5_ctl_repair4_leaf | 4a7cfd4f3e83 | d0553ef5 | 0 | 0 | 136 | 136 | epyc9 |  |
| qfd_dv_s5_red2_leaf | 468d77ec169e | df494675 | 0 | 0 | 233 | 233 | epyc14 |  |
| qfd_dv_s5_sc2_leaf | 09dbfae5cdcd | df494675 | 0 | 0 | 479 | 479 | epyc9 |  |
| qfd_dv_s5_su8_rst3 | db3f2140b672 | df494675 | 0 | 0 | 36 | 36 | intel3 |  |
| qfd_dv_s8_crh_rp1 | a6f9421e0a6d | df494675 | 0 | 0 | 128 | 128 | epyc9 |  |
| qfd_dv_s8_station_tail1_h15_n9_s11_bt3 | 2e448249c932 | 5036f38f | 0 | 0 | 91 | 91 | epyc14 |  |
| qfd_dv_s8_station_tail1_h16_n9_s11_bt3 | efc7816ca503 | 5036f38f | 0 | 0 | 102 | 102 | epyc9 |  |
| qfd_dv_s8_station_tail1_h17_n7_s8_bt3 | c69d4268f0d7 | 5036f38f | 0 | 0 | 86 | 86 | epyc10 |  |
| qfd_dv_s8_station_tail1_h17_n9_s10_bt3 | c6f80412a2d8 | 5036f38f | 0 | 0 | 74 | 74 | epyc10 |  |
| qfd_dv_s8_tap_bounded | 790e3201db00 | df494675 | 0 | 0 | 77 | 77 | epyc14 |  |
| qfd_dv_s8x_prog | 66fba7457844 | df494675 | 0 | 0 | 21 | 21 | intel3 |  |
| qfd_dv_s8x_vmr | 4c6148c307af | df494675 | 0 | 0 | 107 | 107 | epyc10 |  |
| qfd_tile_nk_a0c | f13163598a4b | 5036f38f | 0 | 0 | 426 | 426 | epyc9 |  |
| sle_cland_w120_s_s3 | 26712989e610 | df494675 | 0 | 0 | 4 | 4 | epyc10 |  |
| sle_cland_w2104_s_s34 | 346edbc718db | d0553ef5 | 0 | 0 | 103 | 103 | epyc14 |  |
| sle_cland_w257_e_s6 | 5175e2cf48c7 | df494675 | 0 | 0 | 27 | 27 | intel3 |  |
| sle_cland_w269_w_s6 | b2e5faccabc3 | df494675 | 0 | 0 | 21 | 21 | epyc9 |  |
| sle_cland_w2_e_200 | d300246f8720 | df494675 | 0 | 0 | 0 | 0 | epyc9 |  |
| sle_cland_w457_e_s9 | dbc8f86a87b7 | d0553ef5 | 0 | 0 | 30 | 30 | epyc9 |  |
| sle_cland_w457_s_s9 | 30dbd2e88292 | df494675 | 0 | 0 | 14 | 14 | intel3 |  |
| sle_cland_w515_n | 205980c56fa4 | df494675 | 0 | 0 | 27 | 27 | epyc10 |  |
| sle_cland_w515_n_300 | 2e19de443f80 | df494675 | 0 | 0 | 17 | 17 | epyc14 |  |
| sle_cland_w515_n_301 | 2a8cf1b9ce6c | df494675 | 0 | 0 | 35 | 35 | intel3 |  |
| sle_cland_w515_s_200 | c2ab3f6d9990 | df494675 | 0 | 0 | 37 | 37 | epyc10 |  |
| sle_cland_w515_s_201 | 98a58c711347 | none | 0 | 0 |  | 39 | intel3 |  |
| sle_cland_w517_n_200 | ee80414b943d | 5036f38f | 0 | 0 | 14 | 14 | epyc10 |  |
| sle_cland_w517_n_s10 | dfa901519e28 | df494675 | 0 | 0 | 31 | 31 | epyc10 |  |
| sle_cland_w517_n_s10_1 | d252a0b34577 | df494675 | 0 | 0 | 40 | 40 | epyc9 |  |
| sle_cland_w517_n_s10_2 | fc082a9674e9 | d0553ef5 | 0 | 0 | 21 | 21 | epyc14 |  |
| sle_cland_w517_s_300 | 367a8fa384c3 | df494675 | 0 | 0 | 49 | 49 | epyc14 |  |
| sle_cland_w517_s_301 | 6b8b334b2fcb | df494675 | 0 | 0 | 16 | 16 | epyc9 |  |
| sle_cland_w537_e_s10 | 46a425d7916a | df494675 | 0 | 0 | 33 | 33 | epyc9 |  |
| sle_cland_w537_s_s10 | 6d023b78b1ab | 5036f38f | 0 | 0 | 19 | 19 | epyc14 |  |
| sle_cland_w537_w_s10 | ce8245d4bec2 | 5036f38f | 0 | 0 | 47 | 47 | epyc10 |  |
| sle_cland_w653_w_s12 | 607df2b4b8d9 | df494675 | 0 | 0 | 53 | 53 | epyc10 |  |
| sle_cland_w765_e_200 | ea34fa385307 | df494675 | 0 | 0 | 67 | 67 | epyc9 |  |
| sle_cland_w767_e_200 | 0da2c80b2048 | df494675 | 0 | 0 | 72 | 72 | intel3 |  |
| sle_cland_w94_s_s3 | ec9cb20bdffa | df494675 | 0 | 0 | 3 | 3 | epyc14 |  |
| slw_su_l1__clcc9d0155 | 54dc3460bb4b | d0553ef5 | 0 | 0 | 862 | 862 | epyc10 |  |
| sta_cland_w1081_e_s18 | 2953fa25cd1a | df494675 | 0 | 0 | 90 | 90 | epyc14 |  |
| sta_cland_w1574_e_s26 | bdfecbb5b0de | 5036f38f | 0 | 0 | 142 | 142 | epyc9 |  |
| sta_cland_w259_s_s6 | 8f56ce7d8309 | none | 0 | 0 |  | 7 | epyc14 |  |
| sta_cland_w515_s_s10_1 | 5a3a9d44f130 | df494675 | 0 | 0 | 39 | 39 | epyc9 |  |
| sta_cland_w515_s_s10_2 | 2476841408a9 | df494675 | 0 | 0 | 33 | 33 | epyc14 |  |
| sta_cland_w515_s_s10_3 | f3098fd785ee | df494675 | 0 | 0 | 39 | 39 | intel3 |  |
| sta_cland_w537_s_s10 | 491148c81e96 | df494675 | 0 | 0 | 36 | 36 | intel3 |  |
| sta_cland_w537_s_s10_1 | 444e1bae166d | df494675 | 0 | 0 | 35 | 35 | epyc10 |  |
| sta_cland_w632_e_s11 | 4a6e0c9c7169 | df494675 | 0 | 0 | 28 | 28 | epyc14 |  |
| sta_region_nb0_h15_n9_s11_bt3 | 084734b4b147 | df494675 | 0 | 0 | 134 | 134 | intel3 |  |
| sta_region_nb0_h18_n7_s8_bt3 | 55d011c83e63 | df494675 | 0 | 0 | 93 | 93 | epyc9 |  |

## 2026-12-21 SWEEP-RUNNER FINAL: #592 replay (15) and Y51 re-judge (75) DONE: no verdict changed
- #592 replay of the 15 exposed counted dbs: all 15 OK real 0, markers identical to the recorded rows (hd_ctl 584, slw_su_l1 862, hd_st_n4 291, t46 43, t29cl2e 175, hd_st_k5 92, kv3_io_ft 154, n3_transit 34, eshim_rx 30, t21 89, t24 66, t29c777 93, t47 85, wshim_rx 32, hd_st_str 66). Dry rows only (private results_592.tsv, nothing appended).
- Y51: all 75 DRC-proven HEAD+QC counted dbs re-judged with the current tool: 75 / 75 OK, every one real 0, rises above 0: 0, no sha mismatch left, no failed row. Table above (every unit: old tool, old real, new real, old/new markers).
- Tool check on all 90 result.json files (75 + 15): tool_sha256 afbc5313 in every one (rt/current moved d3c5310c8dfa -> 69ab97306ad2 -> d79aaf114a55 during the runs; same drc_truth.py bytes). Per-file list: sweeprunner/y51/toolsha.txt (local).
- Verdict for Y51: the 157-proven series is NOT overstated by the judge drift: no proven unit turns real > 0 under afbc5313 (qfd_tile_nl_a0c, which is not in the proven set, is the only drifted unit seen: real 2 -> 4).
