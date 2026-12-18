# PR-REVIEW-317-1218

PR #317 "auto_export: follow-up of #311 (blank-blocker entries kept, exact retired status, best-effort marker)"
Head: 6863f84813b9b327c862d8756c996432cba8e2fe (verified with gh; base = #311 merge 63ad44dc). Files: tools/autopilot/auto_export.py, test_auto_export_counted_name.py.
Method: read-only; path-limited archive (tools/autopilot, die_plan, fleet) in a temp dir, deleted afterwards; nothing on the hub, no ledger, no INDEX touched.

## VERDICT: APPROVE (exact head 6863f848...), two non-blocking notes

Tests: test_auto_export_counted_name.py 7 passed; all test_auto_export*.py except pg_supply_join (fixtures outside extraction) 224 passed, 0 failed.

## The four follow-ups
1. Blank blocker kept: VERIFIED. prune now deletes only when the record has its own INDEX row, or when a NON-empty blocker no longer matches a live row. My attack (blocker '' with a nameless row) is kept and the new test asserts it, plus that the entry is dropped once the record gains its own row. Not re-hashed/re-logged every tick any more. Old-format (string) entries are dropped once (one re-evaluation), by design.
   Note A: a blank-blocker entry cannot notice that its blocker later retired (nothing to match); it stays until the record gains its own row. Harmless for exports (the lane's spool enqueue is never blocked; only the scan skips it), but the scan will not re-offer it after the blocking row retires.
2. Exact retired status: VERIFIED. index_row_retired now compares column 10 stripped and upper-cased with RETIRED/RETRACTED; a src-text mention of "retired" no longer unblocks (my p3 mutant restoring the src text check is killed). The exporter itself only writes ARCHIVED-BOTH / the split status, so RETIRED/RETRACTED are manual conventions in the status column; the PR matches that.
3. Which row is named when several block: VERIFIED and tested (first non-retired row; reversed order names the other; retired row skipped; "last row" mutant killed).
4. Marker best-effort: VERIFIED. MARKER_TIMEOUT_S = 20; after the first marker failure on a host the drain does not try that host again (marker_dead). An unreachable host therefore costs at most 20 s per drain, not 120 s per refusal. The refusal is still saved to the ledger before the log line and marker and still logged (test: two refusals, one probe call, both recorded, both logged; mutant that drops the record on marker failure is killed).
   Note B: marker_dead is per host, not per kit. A single kit that fails for a local reason (read-only kit dir, REFUSED-COUNTED-NAME.txt is a directory) switches the marker off for every other kit on that host for the rest of that drain, and because the refusal is remembered, those other kits never get a marker at all (log line only). Prefer to mark a host dead only on timeout/ssh failure (rc 255 / TimeoutError), not on a probe rc from a kit-local error.

## Mutants: 13 run, 11 killed, 2 survived
Killed: retired by src column text again; RETRACTED not recognised; marker timeout back to 120; marker_dead never filled; marker_dead not consulted; last blocker named instead of first; retired rows block again; old-format entry trusted; own-record row does not prune; refusal lost on marker failure; case-sensitive status compare.
Survived: p1 (`blocker and` dropped: with a blank blocker the nameless row matches r[3]=='' so behaviour is the same unless the row vanishes; effectively equivalent); p2 (status match by substring instead of equality: no test has a status that merely contains RETIRED, e.g. NOT-RETIRED; only theoretical since the exporter writes no such status).

## Non-blocking requests
1. Mark a host marker-dead only for a transport failure/timeout, not for a kit-local failure (Note B).
2. Add a test for a status that contains but is not RETIRED, and for a src column that says "retired" with a live status (kills p2).
