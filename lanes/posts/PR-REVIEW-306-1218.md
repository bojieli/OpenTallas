# PR-REVIEW-306-1218 -- bojieli/OpenTallas #306 (SCAN-HOLD: OT_AUTO_EXPORT=0 stage-1 record marker)

Reviewed head: 64548a97faec8f2a4e9c08e1629cb25de74eabe3 (gh pr view 306 headRefOid; equals the author's claim). Base compared: origin/main.
Files: tools/autopilot/auto_export.py, tools/die_plan/signoff.py, tools/autopilot/test_auto_export_scan_hold_1218.py (path-limited git archive, read-only).

VERDICT: REQUEST-CHANGES on 64548a97 (one real regression, findings 1-2; the rest minor)

## Numbered findings
1. REGRESSION (evidence backfill). auto_export.py PROBE `mode == "evidence"` calls unit(arg["signoff"]) without spooled=True. A marked record that the lane DID enqueue and that was exported via the spool is later probed by the evidence backfill (drain, ~line 2177); unit() now returns early (err, no `files`), so the caller sets u['ev_none'] permanently: that unit's kit evidence (land_slots.json, face_guard.json, 1_synth.v) is never pushed to rtx-pro. Reproduced: probe `evidence` on a marked stage-1 record returns {'files': [], 'err': "not enqueued by its lane ..."}; on origin/main the same call has no such early return. Fix: pass spooled=True there (evidence is only asked for ledger state=done units, i.e. already exported), or make the skip opt-in (unit(..., scan_hold=True)) at the three intended call sites. The inverted default (skip unless the caller opts out) is the root cause: any other unit() caller silently inherits the hold. Add a test for evidence mode.
2. Counted list: not safe as a permanent state; see answer (2). No hold-removal or hub-side override exists besides the lane calling auto_export_enqueue by hand. Request: let counted=True ignore the marker (the counter already credits the record; OWNER 11-29 "every counted name is exported"), or add an explicit override plus an age alarm (marked record, counted, unexported > N h), with a test.
3. pick() now logs one line per held record per scan/stage1/counted tick (72 h window, every tick). Prefer log-once keyed by record sha. The pick() log is untested (mutant M8 survives).
4. mode "stage1" considers only the newest stage-1 record of a kit: if the newest is marked, an older unmarked record of that kit is not exported; the kit yields a held unit. Probably intended; document it.
5. The writer docstring says the marker "blocks only the scan"; the code also blocks stage1/counted/evidence modes. Fix wording (and see 1).
6. Test gap: a marker dict lacking `scan` or with scan true is unpinned (mutant M9, `not _ae.get("scan")`, survives). Add one test.

## (1) Correctness of every non-spool path
unit() is the single reader. Callers: spool (spooled=True; an enqueued marked record is exported -- test + mutant M4), counted, scan, stage1 -- all three skip (mutants M1, M10 red) -- and evidence (finding 1: wrongly skipped). Other record selectors do not go through unit(): kit_wave.py 12639/12661 enqueue only when OT_AUTO_EXPORT != "0" (consistent); hub-side AE.enqueue goes to the spool (unaffected); collect()/collect_routed()/collect_counted() drop units having `err`; finish()/write_guard_exported() work from ledger units, never from probe records, so a held unit does not reach them; late-lec/hash modes read ledger rows. EXPORT-HOLD.tsv unchanged (spool_triage test passes). Note: the release step needs signoff.auto_export_enqueue run with OT_AUTO_EXPORT unset (with =0 it returns None by design, signoff.py:4979).

## (2) Counted-list question
Failure scenario: a stage-1 run with OT_AUTO_EXPORT=0 (lane-held, or hub backfill launched from an =0 env, stage1_backfill.py:131) writes record R; the counter later credits the name through R. collect_counted tries each counter ref in order and takes the first without err; if R is the only ref the unit is never exported and the archive/explorer never gets a counted record. Nothing in the PR clears it: no hold removal, no hub override; the only release is the lane (or hub AE.enqueue) enqueueing by hand, and a forgetful lane leaves it permanently unexported (only a log line). A name with a second unmarked ref is fine (loop continues). Verdict: not safe; recommend counted=True bypasses the marker, or an alarm + override.

## (3) Old records / schema
Old records lack the key: unit() reads rec.get("auto_export"); missing or non-dict -> unchanged path (tests test_ordinary_stage1_record_has_no_marker, test_scan_collects_an_ordinary_record; related suites show no new failures). Only new stage1_record output changes (marker added before the write, so only new record shas differ). Only stage1_record writes the marker; minimal-profile OT_AUTO_EXPORT=0 records (e.g. stage2_close kitless re-sign) are unmarked and still scanned as before -- the PR should say stage-1 only. Strict-schema consumers: none found (no jsonschema/additionalProperties over signoff/stage1 records; routed_tier/record_meta use .get; AE.routed_tier_pass stays True on a marked record, asserted by a test).

## (4) The failing tests
Path-limited extraction, tools/autopilot test_auto_export*, test_stage1*, test_export*: origin/main 5 failed / 681 passed; head 5 failed / 689 passed (+8 = new tests). Identical failing set on both: test_auto_export_gaps_1203 (test_compressed_and_missing_files_do_not_stop_the_queue, test_existing_small_first_copy_resumes_pending_bulk), test_auto_export::test_rtx_pull_refresh_uses_configurable_hub_tool, test_stage1_resume::test_launch_queues_the_new_client_then_stops_the_old_unit, test_stage1_routed_class::test_signed_flow_unchanged. The author's 3 are within these; the other 2 are likely extraction-environment effects, identical on main. None is caused by the PR. The die_plan signoff suites were too slow to complete here; not verified on head.

## (5) New tests and mutants
8 new tests: 8 passed on head. 10 own mutants:
- M1 unit skip disabled: KILLED
- M2 invert env check in writer: KILLED
- M3 drop reason: KILLED
- M4 spool skips too: KILLED
- M5 marker scan=True: KILLED
- M6 writer never marks: KILLED
- M7 scan mode stops reporting the held unit: KILLED
- M8 pick() log of lane_hold removed: SURVIVED (untested)
- M9 truthiness hold (`not scan`): SURVIVED
- M10 counted path bypass: KILLED
8 of 10 killed; survivors are findings 3 and 6.

---
# DELTA R2 -- head 0584c9f7521e806606ba9ce61536f5abb6285f09 (verified with gh; previous 64548a97)

VERDICT: APPROVE on 0584c9f7521e806606ba9ce61536f5abb6285f09

Claims checked (diff 64548a97..0584c9f7 read in full):
1. Evidence regression: FIXED. `unit(..., spooled=)` replaced by opt-in `scan_hold=False`; only mode scan and mode stage1 pass scan_hold=True. Spool, counted and evidence never hold. Test test_evidence_backfill_of_an_exported_marked_record_still_lists_its_files passes; mutant N3 (evidence held) red.
2. Counted list: FIXED by bypass (counted sweep exports a marked record; no override needed since the counter credits it). test_counted_sweep_exports_a_marked_record_the_scan_skips passes; mutant N2 red. Scan/stage1 still hold; spool still exports an enqueued record.
3. Tests for pick() log (M8), `not scan` truthiness (M9), marker without scan key / scan true (parametrized): present; M8 and M9 now red.
4. Log noise: skip_note() logs a held record once per record sha (ledger lane_hold_said), repeats after 7 days, prunes older entries; spool lines still logged every tick. Tests + mutants N4, N5, N6, N7 red. Docstrings corrected (stage-1 only, newest-record behaviour of mode stage1 stated).
Tests: new file 17 passed (was 8). Related suites (tools/autopilot test_auto_export*, test_stage1*, test_export*): head 5 failed / 698 passed; origin/main 5 failed / 689 passed; the failing set is identical (gaps_1203 x2, test_rtx_pull_refresh_uses_configurable_hub_tool, test_stage1_resume launch_queues..., test_stage1_routed_class signed_flow_unchanged) -- the author counted 4; my narrow extraction shows one more on both sides, so not PR-caused.
Mutants: my 10 original (adapted to scan_hold) plus 7 new (N1 scan not held, N2 counted held, N3 evidence held, N4 log-once never records, N5 no expiry, N6 spool line dropped, N7 pick bypasses skip_note): 17/17 KILLED, 0 survived.
Residual (non-blocking): die_plan test_signoff* suites not run (slow); the ledger gains a small `lane_hold_said` dict (bounded by the 7-day prune).
