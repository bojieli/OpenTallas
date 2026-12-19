# Review PR #324 at 00ea69662808ff6eb1f66005881410d2ffef206f (base = parent commit)
Verdict: APPROVE (no blocker). Two non-blocking test gaps and two notes, ranked below.

## Checks
1. Selection unchanged: diff of base vs head stage1_tally.py outside the new announcement code is ONE line in tally(): `left.append(...)` gains a 5th element (counted[1]). `left` is only read for stderr/header text (lines ~1097-1105) and by drop_false_left; it never feeds best/prev/waiting/via_pin or any row. The swap guard (lines ~325-360) and the `bound` DIE-BOUND dict line are byte-identical; the new duplicate-key loop is a second read-only pass (seen_pin, dup_pins) and does not touch `bound` (last row still wins, asserted by the test). Other files: INPUTS/OPTIONAL_LEDGERS entries only (no selection).
2. w515 drop is keyed by (die, unit) AND requires a non-blank counted db equal to the FINAL published row db (rows are after tally_marks.apply, where tally_marks.py:986 sets r["odb_sha256"]=verified sha for SIGNOFF+PASS). A NEW unit leaving candidates is kept unless its own row carries its own counted db; the line is never suppressed wholesale. Residual: a unit whose pick-time candidate vanished but whose final db equals the counted db is silent; the published db is the counted one, so the count is unchanged. Acceptable. Hub header today: `1 unit(s) (first: QC sta_cland_w515_s_s10 b12800051d24 -> )`; hub SIGNED-VERIFIED row for it carries b12800051d24..., matching the claim.
3. Mutation (private archive; 123 tests of test_stage1_tally.py pass on head; 154 with test_count_inputs + test_hub_coord):
 - first-only header: RED (test_the_header_names_every_left_unit...)
 - dup header dropped / dup stderr dropped / dup fires on identical rows: RED (test_a_duplicate_die_bound_key...)
 - false alarm kept (return list(left)): RED; blank-db entries dropped: RED; all dropped: RED (3 tests); drop matched by any unit's db: RED
 - .tally.last removed from INPUTS, or OPTIONAL_LEDGERS key renamed: RED (partition test)
 SURVIVORS:
 - S1: delete the call `left = drop_false_left(left, rows)` in _write_locked: 123 pass. The drop rule is tested only by calling drop_false_left directly; no real-publish test with a SIGNED-VERIFIED row proves the w515 alarm vanishes from stderr/header (the docstring implies the publish path covers it; it covers only the non-dropped case).
 - S2: removing .tally.last from BOTH INPUTS and OPTIONAL_LEDGERS together survives (the partition test checks consistency, not membership).
4. Hub replay (read-only ssh intel2; no tally run, it needs the live cache and writes): read DIE-BOUND.tsv, STAGE1-TALLY.tsv, SIGNED-VERIFIED.tsv, PUBLISHED-COUNT.txt. The hub DIE-BOUND.tsv has 5 real conflicting duplicate keys now (QC coll_ft__cl78c7b300 twice, HEAD hd_mesh_e, hd_serdes, hd_st_m); w457/w517 from the PR text are not among them. Hub published 827 routed / 410 signed. I did NOT reproduce 827 and did not try a private-copy replay.

## Findings (ranked)
1. [non-blocking, test] S1: add one real-publish test (a SIGNED-VERIFIED row so the pick db differs; assert no LEFT line in stderr/header; a second unit with no verified row still alarms).
2. [non-blocking, deploy] `.tally.last` is untracked on the hub (git status `??`, not ignored). In INPUTS it is listed by count_inputs.dirty(), so the first publish after deploy runs coord-commit.sh on it (470 KB, then re-committed every hour since each publish rewrites it). The PR says the one-time `git add` waits for COORD's go; in effect the next publish tracks it by itself. If coord-commit.sh fails on it, the publish is refused ("NOT PUBLISHED, count inputs not committed"). Tell COORD before merge; STAGE1-TALLY.tsv is already handled the same way (precedent).
3. [note] Permanent DIE-BOUND DUPLICATE header noise (5 units) until the stale rows are removed: intended; a lane should own that cleanup.
4. [note] OPTIONAL note text matches existing SWAP GUARD OFF behaviour; unchanged.
