# PR-REVIEW-311-1218 (UPDATED: delta review)

## DELTA VERDICT: APPROVE on head 41ce55a7123584358c3956d9df552b47cfdf0bfe (previous review: REQUEST-CHANGES on 260a33b8b83c11c2812e9d5a73417969afb4ecdf)
Read-only; path-limited archive of the head (tools/autopilot, die_plan, fleet) in a temp dir, deleted afterwards. No hub/ledger/INDEX touched; marker attacks ran the real probe script against local temp dirs.

Tests: test_auto_export_counted_name.py 5 passed; all test_auto_export*.py except pg_supply_join (fixtures outside the extraction) 222 passed, 0 failed (the 4 scan_hold failures of my first run were my extraction, confirmed gone).

## Author claims, verified
- Persistence through the real ledger: TRUE (mutant: save_ledger removed -> killed).
- Named once; scan AND stage1 tested: TRUE (stage1-dropped mutant killed).
- `not signoff` clause dropped: TRUE (note infer() would raise on a missing signoff, but export_one's per-unit try catches it and such candidates carry err).
- Log line carries enqueue command + blocking INDEX record: TRUE (mutants dropping --die or the blocker text killed). Same text to REFUSED-COUNTED-NAME.txt via the new `refusal` probe: TRUE.
- Any INDEX row blocks except retired/retracted: TRUE. Pruned when the blocker retires/leaves or the record gains its own row: TRUE (4 prune mutants killed).
- Enqueue rule in the PR body: seen; "w457/w517/w2104/ctl were exported by enqueue" is the author's claim, not checkable from code.
- Refusal saved before log line and marker: TRUE (save-after-marker mutant killed).

## Marker write attacks (real probe code, run locally)
- normal dir: written atomically (.tmp then os.replace).
- symlinked kit dir: written into the real dir, fine.
- kit dir gone / signoff.json missing: silent no-op, prints {}.
- read-only kit dir: probe raises PermissionError, rc != 0 -> probe() raises RuntimeError -> caught in drain ("refusal marker ...: ..."); refusal already saved in the ledger first. Not lost, no crash.
- REFUSED-COUNTED-NAME.txt is a directory: IsADirectoryError, same handling (a stale .REFUSED-COUNTED-NAME.tmp may be left behind; harmless).
- Cost: the marker probe has timeout=120 s, serial per refusal; an unreachable host with many refusals stalls the drain 120 s each (budget only checked between units). Non-blocking.

## Prune logic (attacked by calling prune_counted_name_blocked with crafted rows)
- Retired blocker, own-record row: dropped as designed.
- Legacy entry (string value from the first head): dropped once (one re-hash); fine.
- Blocking INDEX row with an EMPTY record column: blocker '' -> `not blocker` -> entry pruned on every pick -> record re-hashed, re-logged and marker rewritten EVERY tick (memory defeated for that name). A '-' placeholder is kept correctly. Matters only if real INDEX rows can have an empty record column.
- Fail-open: index_row_retired matches the substring RETRACT/RETIRED anywhere in columns 10-11 (status + src free text), so a live row whose src text merely mentions "retired" no longer blocks.
- An entry whose database was later exported under another record id stays until the blocker retires (scan skips it; harmless, the lane enqueues anyway).
- A stale entry cannot block a spool enqueue (pick skip is scan/stage1 only).

## Mutants: 22 valid on the new head, 20 killed, 2 survived
Killed: check removed; db ignored; pick skip off; block never stored; spool refused; first export refused; same db refused; counted not exempt; save_ledger removed; pick skip also spool; stage1 not covered; retired rows block; retired never recognised; no prune call; prune ignores own record; prune ignores blocker retired; marker probe not called; command drops --die; blocker not named in text; save after marker.
Survived: (n7) marker exception handler narrowed (outer per-unit try still catches it: behaviour-equivalent); (n12) blocker taken as the last row instead of the first (which row is named is untested). One no-op mutant discarded.
All 14 mutants of the first review are now killed or equivalent.

## Non-blocking follow-ups
1. Prune: treat an empty blocker record as keep (key the entry on the row's db sha), or show INDEX rows never have an empty record column.
2. index_row_retired: match the status column exactly, not substrings of free text.
3. Test which row is named when several rows block (n12).
4. Make the marker probe best-effort with a shorter timeout.

---
# Original review (head 260a33b8), kept for the record


PR #311 "auto_export: the host scan does not export a second database of an already exported unit name (R83 4)"
Head reviewed: 260a33b8b83c11c2812e9d5a73417969afb4ecdf (tools/autopilot/auto_export.py +25, test_auto_export_counted_name.py +65)
Method: read-only; path-limited git archive of the head (tools/autopilot, tools/die_plan, tools/fleet for imports) in a per-task temp dir, deleted at the end. No hub, ledger or INDEX touched; real drain never run.

## VERDICT: REQUEST-CHANGES (small, no design objection; the guard works, the evidence and the lane-facing signal do not yet)

## Tests
- test_auto_export_counted_name.py: 2 passed.
- test_auto_export*.py (all but test_auto_export_pg_supply_join_1218.py, whose fixtures live outside the extraction): 215 passed, 4 failed, all 4 in test_auto_export_scan_hold_1218.py (KeyError 'lane_hold' / 'auto_export'; extraction-environment suspected, unrelated to this diff, not re-checked on base).
- Mutants: 14 run, 10 killed, 4 survived (m9, m10, m12, m14 below; m13 is behaviour-equivalent under the test mock).

| mutant | result |
|---|---|
| m1 check removed | KILLED |
| m2 compares name only (any row counts as same db) | KILLED |
| m3 remembers nothing (pick skip off, re-hash every tick) | KILLED |
| m4 block never stored | KILLED |
| m5 spool refused | KILLED |
| m6 first export refused | KILLED |
| m7 same db at new path refused | KILLED |
| m8 counted records not exempt | KILLED |
| m11 pick skip applied to spool too | KILLED |
| m9 save_ledger removed (memory not persisted) | SURVIVED |
| m10 "named once" guard removed (`if True`) | SURVIVED |
| m12 stage1 via dropped from the check | SURVIVED |
| m14 `not signoff` exemption removed | SURVIVED |
| m13 save also on list_only | SURVIVED (list_only is not exercised with a block) |

m9: the harness stubs save_ledger, so "remembered in the ledger" is only proven in memory. m10: unreachable in the test because pick() already skips the second tick; the named-once assertion tests the pick skip, not the say-guard. m12: the PR body claims "all vias" but no test uses via=stage1.

## Answers
(1) Correctness. It hashes every file of the unit (6_final.odb plus the others in u['files']/display) in export_one, then compares the sha of 6_final.odb with column 7 of every INDEX row whose die and element equal the inferred ones. The hash is the existing one; the check adds no hashing. Cost: one full hash of 1-20 GB per scan/stage1 record, once, because pick() skips a remembered record before export_one. "Named once": ledger.json key counted_name_blocked {record: odb sha}, written through save_ledger (whole-ledger dump). It is never pruned or re-evaluated and grows by one entry per refused record (small, but unbounded; scan window is 72 h so it grows only as fast as refusals). Hash failure: unreadable/missing/timeout returns earlier in export_one ("hash ...: unreadable, unit left for the next run") before the check is reached, so nothing is exported (effectively closed) but the record is retried and re-hashed every tick, with nothing remembered (that is the pre-existing behaviour, not new). Fail-open spots: infer() can return die '_' / 'unassigned' or a die different from the INDEX die, then `same` is empty and the record counts as a first export (opens the guard); and all INDEX rows count, including ROUTED-tier and "(record verdict X)" not-signed rows, so a name with only a ROUTED row also blocks.
(2) Flows. Spool enqueues (--regate-supersede, --supersede-die, explicit QC repair export, R-MINIMAL kitless re-sign filed by enqueue) are via=spool and exempt: still reachable, documented only in the PR body and in a drain-log line that says "its lane enqueues it explicitly" without the command. Same database at a new path (SUPERSEDE-RECORD): exempt by sha match (test covers it). Counted-credited (collect_counted, via=count, counted=True): exempt. Anything the scan found by itself on a changed database (repaired odb re-exported by scan, a re-sign after an ECO that changed the odb, AGIdock metadata re-export where the odb changed) is now refused. I cannot establish from the code whether w457/w517 were exported through scan or enqueue; lane owners must confirm. Explorer pack/viewability follows the export, so a refused database never gets packed.
(3) Bypass. By design: spool, count (collect_counted), release_held, evidence mode (re-uses exported rows). Not bypasses of the intended class. The check lives in export_one, reached by drain from scan/stage1/spool/count candidates only; a ledger unit already in state agi/meta that gets counted=True (line ~1744) is exempt, fine. Consistent with PR #306 scan_hold (scan/stage1 only; marker defects are checked first, then the new skip in pick comes after export_hold/receipt errors so those are still reported). One inconsistency: #306 refuses before hashing, this one after hashing.
(4) Tests: see above; solid for the 8 requested behaviours except persistence and stage1.
(5) Stuck scenario. Yes: a legitimately new gated database for a counted name found only by scan/stage1 is refused forever (blocked entry never re-evaluated, even if the INDEX row it was compared with is later retired or replaced), and the only signal is one line in the hub drain log at first sight. No alert, no skip file, no lane-facing note, and the line does not carry the enqueue command or the blocking row's sha. A lane that does not read the drain log will never notice. Also the 72 h scan window plus the remembered refusal means the line is not repeated.

## Numbered requests
1. Add a test with save_ledger not stubbed (real ledger file) proving counted_name_blocked is persisted and a fresh load skips the hash (kills m9).
2. Add a via=stage1 test and an assertion that the refusal line is printed exactly once across two ticks through the say-guard (kills m12, m10); also a counted-less signoff-less case or remove the dead `not u.get('signoff')` clause (m14).
3. Make the refusal visible to the lane: use the existing alert/skip-note channel (skip_note path) or write a file the lane reads, and put the exact enqueue command and the INDEX row's odb sha in the text.
4. Decide and state whether ROUTED-tier and "(record verdict X)" not-signed rows count as "already has" (as now) or only SIGNED rows; the current choice blocks a first SIGNED export on a new database of a name that has only a ROUTED row.
5. Re-evaluate or drop a counted_name_blocked entry when the INDEX no longer has a row of that name (stale block), and bound the dict (prune by the scan window).
6. Document the "scan no longer re-exports a repaired database under an existing name; enqueue it" rule where lanes read it (AGENTS.md / enqueue help), and name which lanes (w457/w517 style) used the scan.
