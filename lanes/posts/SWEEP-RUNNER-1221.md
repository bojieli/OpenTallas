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
