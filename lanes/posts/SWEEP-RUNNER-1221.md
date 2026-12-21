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
