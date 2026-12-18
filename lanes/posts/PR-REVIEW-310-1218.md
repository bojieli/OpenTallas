# PR-REVIEW-310-1218 (UPDATED, round 4: conflict-resolution glance)

## ROUND 4: head 028f31a8635e525bbb3b6795a76d2059f26cfb29 (gh-verified full sha; approved head d8d93221235e; base = origin/main 858fcc7496bc, which equals the merge-base)

### VERDICT R4: APPROVE on 028f31a8635e (the merge is clean; #308/#311/#316/#317 intact)

- Diff vs origin/main is ONLY #310: 5 files, 462 insertions, 7 deletions. count_inputs.py (+SWAP-ALLOWED.tsv in INPUTS), hub_coord.py (+1 OPTIONAL_LEDGERS line), stage1_tally.py (the swap guard hunks: tally() signature + guard block, change_rows via_pin, _write_locked wiring, headers; `baseline(lanes)` moved before the tally call and the later duplicate call removed: one call remains), swap_allowed.py (new), test_stage1_tally.py (259 added lines, 0 deleted: the conflict resolution kept both sides). tally_marks.py, auto_export.py and every other file are untouched, so nothing from #308 (tally_marks bound_obligation), #311/#317 (auto_export counted_name_blocker), #316 (unknown_after_drop_line) is reverted or duplicated.
- Tests: 586 pass (test_stage1_tally, test_tally_marks, test_hub_coord, test_count_inputs, all 31 test_auto_export*.py).
- Mutants: 22 run on the merged code, 21 killed, 1 survived. #310 (11): condition inverted, row by unit only, guard off, pin to counted db authorises, waiting blocks publish, left announcement removed, blank-record db compare removed, writer die map wrong, dry-run writes, gate path not required, duplicate allowed: all killed. #308 (4): mark kept when it names another db, unbound mark not labelled, stale mark not replaced, no-counted-db guard removed: all killed. #316 (2): dropped-count wrong killed; 'unknown includes FAIL rows' survived (equivalent: drc_state labels a FAIL row 'fail', never 'unknown', so the exclusion is redundant). #311/#317 (5): no block for scan/stage1, counted exempt removed, same db at a new path blocked, retired rows block, refusal text without enqueue: all killed.
- PR body text (pin line only while the counted db is still a candidate, else 'COUNTED RECORD LEFT THE CANDIDATES'; gate text path shape only) matches what I verified in R3.

Scratch dir removed after this post. Earlier rounds follow unchanged.

----------------------------------------------------------------

# PR-REVIEW-310-1218 (UPDATED, round 3)

## ROUND 3: head d8d93221235e370c4a4d5c69ab117d94fb9ec3aa (gh-verified full sha; R2 head c8adfb1152d6, round 1 head ec8717a3d598)

### VERDICT R3: APPROVE on d8d93221235e (with 3 non-blocking notes)

Both R2 P1 defects are fixed and tested; the earlier survivors are killed. No blocking finding remains.

- R2-1 writer die names: FIXED. On the live index copy (intel2 index, 13:5x): `add --die KV --unit kv3_pv_v3ne --record ad69a80b... --write` is accepted and writes `KV<tab>kv3_pv_v3ne<tab>...<tab>ubuntu<tab>UTC`; `--die qwen_kvsys` is refused ("use KV, not the archive name qwen_kvsys"); `--die XX` refused; a KV row for an HEAD unit (hd_mesh_e) refused (unit not in the index under die qwen_kvsys). End to end: I published a copy of the pins-emptied state with the CLI-written row: waiting 18 -> 17, kv3_pv_v3ne released. The CLI now produces a working permission.
- R2-2 blank-record units: FIXED for the guard, with one behaviour to know (note N1). The guard now identifies a blank-record counted unit by its counted database sha: a different candidate database waits; a pin to another db prints the pin line (unit test + mutants R5/R7/R8 killed). The real w457/w517 pre-publish dry run (baseline = coord commit 6b2a289b1cb tally, DIE-BOUND of today): both units are swapped to the pinned repaired databases and are ANNOUNCED, but under 'COUNTED RECORD LEFT THE CANDIDATES: unit QC sle_cland_w457_e_s9 counted record 83ec8d8b6862 -> c2ee9e194962' (and w517 97b8d14d347f -> 0bd2451dac44), not under 'SWAP VIA DIE-BOUND PIN', because the old signed database is no longer an evidence candidate (routed_evidence False, tier SIGNED-OFF) so the pin branch is never reached. Header and stderr carry the LEFT note; pin line count 0. So the swap is no longer silent, but the expectation "a pin line" holds only while the counted database is still among the candidates.
- Survivors: M5 (stage1=no baseline row held) now KILLED by test_a_baseline_row_that_was_not_counted_is_never_held; die-map and blank-record tests added (test_the_writer_takes_the_tally_die_names_and_refuses_the_archive_names, test_a_unit_counted_with_a_blank_record_is_guarded_by_its_database).
- Tests: 272 pass (test_stage1_tally, test_hub_coord, test_count_inputs).

### Live-copy replays (copies of intel2 ~/coord/lanes + cache + index + 2237 record bodies; head code; nothing written to the hub)
- Today's pins: 0 candidates waiting, 0 pin swaps; headline signed 410, stage-1 760 in my reconstruction (hub's published 827: my tier regeneration is not hub-faithful, see N3).
- DIE-BOUND and RECORD-PICK-LEGACY emptied: 18 waiting (S81 10, HEAD 3, KV 5 including v2e, v3ne, v4e, v5ne, v7e), as expected; header 'CANDIDATE WAITING: 18'; publish rc 0.
- w457/w517 dry run: above.
- 'LEFT' volume: my reconstruction prints 42 (44 on the 13:25 baseline = those 42 + w457 + w517). The author's hub dry run says 1 (QC sta_cland_w515_s_s10). I cannot reproduce the hub number on a copy (452 units differ between my regenerated tiers and the hub's published rows with identical code), so I do not contradict it; 42 is a reconstruction artefact, the hub figure should be taken from the hub run. Ask: post the hub's per-unit LEFT line count again after the next real publish.

### Mutants R3: 43 run (round-1 18 adapted + 16 round-2 + 9 new), 41 killed, 2 survived
New 9: R1 KV mapped to the wrong archive die, R2 HEAD mapped wrong, R3 archive die name accepted, R4 index lookup without mapping, R5 blank record never 'changed', R6 blank record always 'changed', R7 blank-record prev looked up by record, R8 blank rows not kept, R9 blank-db unit not held when waiting: all killed except R6.
Survivors: N15 (atomic rename replaced by in-place write: not observable by a unit test, accepted) and R6 (blank-record unit treated as changed even when the best candidate is the same database; effect is only that a same-db record change is held instead of taken, which the held set makes harmless; add a same-db blank-record case if you want it pinned).

### Non-blocking notes
N1. A pin line only appears while the counted database is still a candidate; when it is not (w457/w517 class), the swap is announced as LEFT. Say so in the PR body, so COORD does not grep for the wrong phrase.
N2. Gate text 'a/b' style paths are checked by shape only; the existence of the cited evidence path is not verified.
N3. Replays on a copy cannot reproduce the hub's tier file; the LEFT volume must be read from the hub's own publish.

Scratch dir removed after this post. Earlier rounds follow unchanged.

----------------------------------------------------------------

# PR-REVIEW-310-1218 (UPDATED, delta round R2)

## ROUND 2: head c8adfb1152d6544b134b7f03d014b34ee658fc3e (gh-verified full sha; round 1 head was ec8717a3d598dc18999ae8f5ff21cabaa9c8b192)

### VERDICT R2: REQUEST-CHANGES on c8adfb1152d6

F1, F2, F3 and most writer items are fixed and tested, but two defects remain that make the new controls not do what the PR says:

R2-1 [P1, writer produces dead rows] swap_allowed.py validates die/unit against the ARCHIVE INDEX die vocabulary (s81, s81_head, qwen_compute, qwen_kvsys) while the reader and the tally key rows by the SHORT die (S81, HEAD, QC, KV). On the live index (copied from intel2, 13:44): `add --die KV --unit kv3_pv_v3ne --record ad69a80b...` is REFUSED ("KV kv3_pv_v3ne is not a unit of the archive index"); `--die qwen_kvsys` is accepted and written, and then never matches: I published a copy with that row and the candidate stayed waiting (18 waiting before and after); the same row hand-edited to `KV` released it (16 waiting). So every row the CLI can produce is a no-op permission, and the only working permission is a hand-edit that bypasses all the writer's checks. The test passes because its fixture index uses die "KV" (test _index(tmp_path, [("KV", "a", r2)])): the fixture agrees with itself, not with the real index. Fix: map the short die to the index die (S81->s81, HEAD->s81_head, QC->qwen_compute, KV->qwen_kvsys) in check(), refuse index die names for --die, and make the test use a real-shaped index row.

R2-2 [P1, guard blind to units counted without a record id] `keep` only holds rows with a non-empty `record`. In the live baseline 59 stage-1 units have a blank record (STAGE1-TALLY.tsv record column empty): S81 11, KV 26, QC 18, HEAD 3, HBM 1 (EVIDENCE basis 58, SIGNOFF 1; HBM parked). For these the guard is off: a newer candidate or a pin swaps them silently and without the SWAP VIA DIE-BOUND PIN line. The exact case you asked me to check: w457 / w517 at the 13:25 baseline (tally of commit 6b2a289b1cb) were counted with record "-" (databases 83ec8d8b / 97b8d14d); a pre-publish dry run of the head on that baseline with today's DIE-BOUND rows swaps them to dbc8f86a / fc082a96 and prints NO 'SWAP VIA DIE-BOUND PIN' line (0 pin lines, no header note, no COUNT-CHANGES cause). The author's claim holds only for units whose baseline row has a record. Fix: when the baseline record is blank, key the guard on the counted database sha (odb_sha256) instead (hold or announce a change of record/database), or refuse to publish an un-guardable counted unit silently: print them in the header.

R2-3 [P3, validate on the hub] The faithful replay of the 41 'COUNTED RECORD LEFT THE CANDIDATES' lines I got is NOT reliable: my reconstruction of the tier file (routed_tier.py on the copied index, cache and 2237 record bodies) differs from the hub's own published rows in 452 units even with no change of code (published headline routed 760 vs hub 827), because tier classification reads hub-only files. So I cannot say whether 41 is real or noise. If real and stable, F2's announcement fires every hourly publish for 41 units (alarm fatigue); please post the count of `left` lines on a hub dry run (write to a coord copy) before merge.

### Verification of the author's claims (c8adfb1152d6)

- F1 pin to ANOTHER database: swaps and is announced for units whose baseline row has a record: unit tests pass and mutants N1 (pin to the counted db authorises a record change), N2 (announcement removed), N5 (COUNT-CHANGES cause removed), N6 (via_pin not appended) are all killed. A pin to the counted database authorises nothing (a newer record waits): verified by N1 killed. Live copy with today's DIE-BOUND (83 rows) and RECORD-PICK-LEGACY: 0 candidates waiting, 0 pin swaps, headline signed 410, stage-1 S81 392 / HEAD 30 / QC 187 / KV 151 (unchanged by the guard; 760). With both lists emptied: 18 counted units waiting (S81 10, HEAD 3, KV 5 = the ungated 96 nm re-trims v2e, v3ne, v4e, v5ne, v7e), 18 'candidate waiting' lines, header 'CANDIDATE WAITING: 18'. BUT the w457/w517 pin swap is unannounced (R2-2).
- F2 'COUNTED RECORD LEFT THE CANDIDATES': announced (stderr line per unit, header 'COUNTED RECORD LEFT THE CANDIDATES: n unit(s) (first: ...)'); lookup is now over the pre-pin candidates (N7 killed). Volume unverified (R2-3).
- F3 'SWAP GUARD OFF: no baseline': header only; killed N4 and N16. On the previous head a no-baseline run printed it only as the old advisory; now present.
- Writer: dry run is the default (N8 killed), resolves coord through hub_coord (verified: off-hub without COUNT_COORD_ALLOW_NONHUB exits 1 with the hub message), refuses unit not in index, record not in index for that unit, gate < 20 chars, gate with no path ('a/b' shape only: existence of the cited path is not checked), duplicate, torn last row (all verified by CLI on the live index copy), writes author and UTC columns, keeps SWAP-ALLOWED.tsv.bak-<UTC>, atomic rename. Remaining: R2-1. Same-uid statement is in the docstring and the PR body: agreed, detective only.
- Tests: 269 pass at the head (test_stage1_tally, test_hub_coord, test_count_inputs).

### Mutants R2: 34 run (my 18 from round 1 adapted + 16 new), 32 killed, 2 survived
New (16): N1 pin to the counted db authorises, N2 pin announcement removed, N3 left announcement removed, N4 guard-off header removed, N5 COUNT-CHANGES pin cause removed, N6 via_pin not appended, N7 left-lookup on narrowed cite, N8 dry-run writes, N9 min gate length removed, N10 path requirement removed, N11 index unit check removed, N12 record-in-index check removed, N13 .bak removed, N14 author column dropped, N15 atomic rename replaced by in-place write, N16 guard-off header condition off: all killed except N15 (atomicity cannot be observed by a unit test: acceptable).
Round-1 18: all killed now except M5 (a baseline row with stage1=no that still carries a record is held: keep without the `stage1 == "yes"` condition): the test for 'never holds a first-time unit' uses an absent baseline row, not a stage1=no row. Add that case. Missing too: no test of the real die vocabulary (R2-1) and none of a blank-record counted unit (R2-2): both would have been killed by a mutant I could not write because the behaviour is untested.

Scratch dir removed after this post. Round 1 text follows unchanged.

----------------------------------------------------------------

# PR-REVIEW-310-1218: stage1_tally SWAP-ALLOWED.tsv guard (R83 3)

Head reviewed: ec8717a3d598dc18999ae8f5ff21cabaa9c8b192 (base 8ce6c0dea9b). Read-only; path-limited git archive of tools/autopilot (+ the sibling tools the harness imports), live ledgers COPIED from intel2 ~/coord/lanes (top-level *.tsv, .tally.last, evidence/*.tsv) and the counter cache/index; everything run on the copies. Nothing written to the hub.

## VERDICT: REQUEST-CHANGES (on ec8717a3d598)

The core rule is correct for the cases it was built for and never blocks a publish. But the PR body's central claim about pins is false (a DIE-BOUND pin to another database moves a counted unit with no row), two silent-swap paths are not announced, the writer has none of the guards the task asks about beyond flock/append-only, and three mutants survive.

## Numbered findings

1. [P1, claim false] A DIE-BOUND pin to a different database moves a counted unit WITHOUT a SWAP-ALLOWED row, silently. `cite` is narrowed to the pinned database BEFORE the guard runs, so the counted record is not in `cite`, `prev` is empty and the guard does nothing (stage1_tally.py tally(), the `cite = [c for c in cite if want and ...]` line then `prev = [c for c in cite if c.get("record") == counted]`). Reproduced (scratch test: counted r1/X, candidate r2/Y, bound={unit: Y}: result r2, waiting list empty). The PR body says "a pin that moves a counted unit to another record needs a row too" and the rollout note says the repaired w457/w517 pins "will need rows": neither is true; the pin alone swaps them. Either apply the guard to the pre-narrowing candidate set (hold the counted record when the pin names another record and no row exists) or correct the text and say plainly that DIE-BOUND is a second, ungated permission path. As written the guard's "only a row can change a counted record" invariant does not hold.
2. [P2] Silent swap when the counted record leaves the candidate set. "A counted record that is no longer among the candidates cannot be kept" is the right call for retraction and for db_gone/deleted records, but the same branch also fires when the counted record merely loses `routed_evidence` (an export HOLD row, a flapping index entry): the unit then takes the newest other candidate with no row and no message. Reproduced (EVIDENCE-LOST, GONE: new record picked, waiting list empty). That is the 12:41 incident class again through a different door. Cost of a fix is small: when counted was in the baseline and is absent from `cite` while another record is picked, print one stderr line and add it to the header note ("counted record left the candidates: unit X now cites Y, no row").
3. [P2] Guard silently off when the baseline is unreadable. `keep` comes from `baseline(lanes)`; with no baseline `keep={}` and nothing waits. The only message is the pre-existing "no baseline tally" ADVISORY, which does not say the swap guard is off. Add that to the advisory. Also `.tally.last` is untracked and a restored/older baseline makes the guard pull a unit BACK to an old counted record (still in candidates): note it.
4. [P2, writer] swap_allowed.py add has: flock on the file, append only, header on create, duplicate refusal, torn-last-row refusal, 64-hex lowercase check, non-empty die/unit/gate. It does NOT have: dry-run (there is none; add writes immediately), .bak, atomic write (it is an append, flush but no fsync), content-match/preimage check, `--coord` resolution through hub_coord (it creates `<coord>/lanes/` anywhere, so on a non-hub host it silently writes a stray ledger no count reads), unit-exists check, candidate-exists-in-index check, die validated against DIES, minimum gate-text content (a one-character gate "g" is accepted; verified), author or timestamp column. A typo in the unit (`NOSUCHUNIT` accepted, verified) is a permission that silently never matches. Require: unit exists in STAGE1-TALLY, record present in the tiers/index, die in KV/S81/HEAD/QC, a timestamp and `$USER`/lane column, a gate text that names a result file (or a --result PATH that exists), and a `--dry-run` default with `--write` to commit.
5. [Plainly] A lane can self-grant: same uid, the file is world-writable by the lane and any editor, the reader takes no lock and checks nothing about the author. The only audit is that count_inputs commits the file at the next publish (git history under the publishing identity, not the lane's) and the header line CANDIDATE WAITING disappears when a row lands. That is detective at best, and weaker than it looks because the commit author is the count publisher. Recommend a column for the requesting lane, a rule that the row's gate text cites a COORD-visible post, and that the publish header list rows added since the last publish ("SWAP-ALLOWED rows new this run: ...") so a self-granted row is at least announced in the count itself.
6. [P3] Rows are per (die, unit, record). A donor change that alias-credits N units needs N rows; there is no wildcard by design, fine, but state it. Same database re-exported under a new record id waits as a candidate (verified: SAME-DB case holds r1, lists r2) and needs a row for no count gain; if the record id is path-derived this will recur.
7. [P3] Better-evidence candidates now wait too. In the 18 waiting units of my run, 2 S81 columns have a candidate that is ROUTED+DRC against a counted ROUTED, and ot_s81sl_kv_leaf__t5 has ROUTED+DRC+TIMING against ROUTED+DRC. That is the intended trade (every swap needs a gate row) but there is no tool to list the waiting candidates with their evidence delta for COORD; the stderr lines carry only 12-hex ids. Add evidence tier and generated time to the per-unit line.
8. [P3] swap_allowed.py `list` prints a trailing blank line and mixes the malformed note into one print; cosmetic.
9. Tests: the two new tests run the real S.write publish path with a real waiting candidate (header, stderr, one swap row after a row). Good. Gaps: no test that a unit not counted before (stage1 no or absent) is never held; no test of a pin; no test of the counted-record-gone paths; no test of writer torn-row refusal. See mutants.

## (1) SAFETY / COUNT INTEGRITY answers

Held correctly: counted unit whose newest candidate has no row keeps its record (18 held in the experiment below). Not held, correctly: first-time units (no baseline record: `keep` only has stage1=yes rows); counted record under COUNT-DO-NOT-COUNT (held records are removed from `cite` first, so the unit moves to the unheld record with no row; verified HELD case yields the other record, stage1 yes); records withdrawn by the hold list; same-database/ALIAS donors (the guard keys on the unit's own counted record; alias units get their own row each). Not held, but should be announced (findings 1, 2): counted record absent from candidates (db_gone/deleted, evidence lost), and any DIE-BOUND pin to another record. Stuck-forever check: nothing is stuck permanently, because (a) a row unblocks, (b) a counted record that leaves the candidates is replaced automatically. db_gone is a post-pick mark on the counted database; the counted record stays among candidates, so a unit whose counted database is gone keeps the dead record and the (possibly good) replacement candidate waits until a row exists, with the unit carrying the bytes_gone mark meanwhile: that is a deliberate gate but it means a deleted-database unit cannot self-repair, a row is mandatory. old-stack reroutes owed, relaunch swaps (the 12-17 column swaps), same-record re-export all require a row; none automatic.

Live-copy run (head code, live hub inputs copied 13:19 hub state, tiers regenerated with routed_tier.py):
- As the hub is today (DIE-BOUND 83 rows, RECORD-PICK-LEGACY 104 rows): 0 candidates waiting; PR rows == main-version rows (published numbers identical: S81 392, HEAD 30, QC 187, KV 151 stage 1). The pins already hold the incident units, so the guard is a no-op today.
- With DIE-BOUND and RECORD-PICK-LEGACY emptied (what the PR claims the guard replaces; COUNT_LEDGER_FLOOR=0 to pass the floor gate on the copy): main version swaps 18 counted units' records; the PR holds all 18 (S81 10, HEAD 3, KV 5) and prints candidate waiting for each plus the header note. All 18 are counted units and none should swap without a gate, with two nuances: the five KV (kv3_pv_v2e, v3ne, v4e, v5ne, v7e, candidates generated 12-18 17:24-17:48 = the ungated 96 nm re-trims) are the exact incident class and should wait; 3 S81 columns and kv_leaf_t5 are better-evidence candidates (finding 7) that will want rows.
- w457 / w517 (dbc8f86a / fc082a96): NOT among the waiting units in this run: they are DIE-BOUND pins, and finding 1 says a pin moves them with no row. The author expects them to wait; they do not.

## (3) Publish path

Verified on the live copy through `stage1_tally.py main()` (the same S.write): rc 0, stderr `candidate waiting: ...` line per unit plus `CANDIDATE WAITING: 18 counted unit(s) ...`, and PUBLISHED-COUNT.txt header carries the same note. Absent SWAP-ALLOWED.tsv is accepted (OPTIONAL_LEDGERS), publish proceeds. Never blocks: confirmed by mutant M9 killed. The test_hub_coord / test_count_inputs partition tests (154 pass) accept the new optional ledger.

## (4) Precedence

Order is: DIE-BOUND narrows `cite` -> RECORD-PICK-LEGACY chooses the order inside pick_record -> guard compares the pick to the counted record -> COUNT-DO-NOT-COUNT has already removed held records from `cite` (so a hold beats the guard: correct). Consequences: legacy pick is a candidate the guard holds against (verified LEGACY case: counted r2 kept when legacy picks r1). A pin to another db bypasses the guard (finding 1). Holds win over the guard, as they should.

## (5) Tests and mutants

Existing: 108 tests in test_stage1_tally.py pass at the head; the two new ones pass (2 passed under -k). Own mutants (18, run against `-k "waiting or swap_allowed"`):

KILLED 15: M1 condition inverted; M3 row matched by unit only; M4 row matched by record only; M6 waiting list not appended; M7 stderr summary removed; M8 header note removed; M9 waiting returns [] (blocks the publish); M10 guard off (keep never passed); M11 short hex accepted; M12 gate text not required; M13 duplicate refusal removed; M15 die ignored in read; M16 malformed rows not reported; M17 per-unit stderr line removed; M18 held record not substituted.
SURVIVED 3:
- M2 hold only units whose baseline row is also signed=yes (hold only some evidence classes): the only waiting-candidate fixture unit `a` is signed in the CACHE plan, so no test counts a signed=no unit. The code holds both; the test gap lets a regression to signed-only through. Add a signed=no case.
- M5 keep includes units whose baseline stage1 is not yes (first-time/uncounted unit held): no test publishes a unit whose previous row was stage1 no. This is the exact "first-time unit held" requirement; add the test.
- M14 torn-row refusal removed in the writer: no test.
Not applicable: "db sha not compared": the row names only the record id (a 64-hex), the database is not part of the permission key; a record id is a content hash of the record so this is acceptable, but then say the db sha is NOT in the row. "dry-run writes": there is no dry-run (finding 4).

Scratch tests I added (not part of the PR) reproduced findings 1, 2 and the HELD/SAME-DB/LEGACY behaviours.

Scratch dir removed after this post.
