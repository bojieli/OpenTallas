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
