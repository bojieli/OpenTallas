# PR-REVIEW-167 (REVIEW-167, Sonnet) -- pcclk_record writer for lanes/PCCLK-CHECK.tsv

PR #167, head ee86af77fb7db2df1ba4d79fb4abd4b75a413430 (verified with gh). Files: tools/autopilot/pcclk_record.py (+146), tools/autopilot/test_pcclk_record.py (+104).
Method: path-limited git archive of the two files; all runs on temp COORD_DIR copies with a fake coord-commit.sh. The real hub file and the real coord-commit.sh were never written or run (hub read once, read-only, via ssh cat).

## VERDICT: APPROVE, with three non-blocking follow-ups (F1-F3 below)

Nothing found that writes a wrong row, loses a row, or interleaves rows. The weaknesses are in the trust model (section 3), which is the same as the reference script's, and in recovery and test gaps.

## 1/2. Claims reproduced

- Tests: 10 passed (python 3.12 venv).
- Bad verdict (MAYBE): refused, rc 2, nothing written (test and by mutation).
- Record sha mismatch, and ssh failure: record_sha returns [] for an unreachable host (the ssh stdout is empty, so `rs != [db]` refuses; the exit code is ignored but empty output refuses anyway). I ran the real record_sha against a nonexistent host: returned []. A timeout raises TimeoutExpired, a traceback before any write, which is safe.
- Uppercase db sha: refused (not 64 lowercase hex). Short sha refused. A record whose odb_sha256 is uppercase is not matched by the regex, so the result is [] and it refuses (fail-closed; a legitimate uppercase record would be refused too, which is acceptable).
- Duplicate in file (any verdict) and duplicate in the manifest: refused. File duplicates are checked under the flock after re-reading the file (line 99 comes after line 98); mutating this to a stale empty set is killed.
- Tab, newline and CR in the note: refused. A tab in the note is also what makes injected rows impossible: I tried \x0c, \x0b, \x1e, \x85, U+2028 in the note (str.splitlines treats these as line breaks, and the reader uses splitlines). The writer accepts them, but a forged second row in the note would need a tab, which is refused, so the reader sees no forged PASS row.
- Huge note: a 5 MB note is accepted (no length cap), written in one piece.
- File lacking a trailing newline: the writer prepends "\n", so the rows stay separate (checked on a copy).
- Concurrency: 14 processes at once (12 distinct rows with 3 KB notes each, plus the same row 3 times; fake commit). Result: 12 rows plus the old rows, exactly 15 lines, 0 duplicate keys, all rows well-formed 3-column; of the 3 identical writers exactly one succeeded and two got rc 2. No interleaving or loss. The dup check and the write both happen under LOCK_EX on the same fd.
- Crash/commit failure: with coord-commit.sh exiting 1, rc 1 and the file keeps the row (documented). A re-run then refuses "duplicate ... already in PCCLK-CHECK.tsv" with rc 2 and the text "REFUSED (nothing written)", so the writer itself can never retry the commit. Recovery is to run coord-commit.sh by hand for lanes/PCCLK-CHECK.tsv; no message or doc says this (F1).
- Dry-run: writes nothing (test, mutant killed).

## 3. Evidence gate and trust model (stated plainly)

What the writer binds: (a) the db sha the caller names equals the odb_sha256 field in a record's stage1/signoff.json read live over ssh (exactly one distinct value); (b) the verdict the caller names equals the verdict token in a PCCLK line in a log file the caller names, found after a header line matching `^== .*record odb <first 16 hex of the sha>`.

What it does not bind:
- The log is a caller-supplied local file. I fed a 2-line hand-typed log (`== x record odb <sha16>` then `PCCLK {"verdict": "PASS"}`) and verify() accepted it (accepted: True). Nothing ties the log to an actual pc_clk_check run: no tool sha, no rt sha, no mtime, no db sha inside the PCCLK line (tools/die_plan/pc_clk_check.py prints only `PCCLK {instances, open, verdict} rows[:12]`; it has no db sha).
- The header `== ... record odb` is emitted by no code in the repo (grep over tools and bin: no hit); it is the convention of the author's wrapper. The format coupling is therefore to an unversioned script, and the match uses only a 16-hex prefix.
- The "database sha" is not re-hashed from the odb: the writer trusts the odb_sha256 string recorded in signoff.json (a claim made by the record builder), not the db bytes. The check proves "this record claims this sha", not "this db was clock-pin checked".
- A PASS with `"open": 5` in the same line would still be accepted, since only the verdict token is read; the greedy regex takes the last `"verdict": "X"}` on the line.
- record_host and record_signoff are concatenated into the ssh command (`cat <path>`, host as an argv element), so a host starting with `-` or a path with `;` is passed through. The manifest is trusted input, so this is not an exploit by itself.

So the gate is an anti-typo and anti-drift gate (wrong sha, wrong verdict, duplicate, concurrent writers), not an anti-forgery gate; a caller who can write a log and a manifest can mint a PASS for any db whose record names that sha. This equals the old hand-append trust level plus mechanical checks. A stronger binding would have pc_clk_check.py print the db sha and tool sha in the PCCLK line (or write PCCLK_OUT json) and the writer re-read that (F2).

## 4. Reader compatibility

Hub file read-only: header comment line, then rows `<64hex>\t<VERDICT>\t<note>\n`; the six rows added 12-17 have exactly that shape with LF endings. The writer emits `f"{db}\t{v}\t{note}\n"`, identical. Readers: routed_tier.pc_clock_passed (via sidecar, `splitlines`, skips `#` and blank, needs >=2 tab columns, HEX64 match on column 0, verdict `.strip() == "PASS"`, any non-PASS row for a sha removes it) and count_inputs/stage1_tally/hub_coord only name the file (move/hash it). A malformed line is skipped per line and cannot drop the others or flip a verdict. One latent reader risk, not introduced by the PR: read_text() raises UnicodeDecodeError (not OSError) on invalid UTF-8, which would crash the reader for all rows; the writer cannot produce invalid UTF-8 (a lone surrogate in the manifest note raises before os.write, after the .bak was made).
Design consequence: refusing every already-present sha means an OPEN or NOT-RUN row can never be superseded by a PASS through this writer, and the reader ANDs rows, so a later PASS would not lift an OPEN anyway. Consistent, but worth stating in the docstring.

## 5. Mutation check (mine, 17 mutants on the PR's test file)

Killed (14): verdict set, record sha, log verdict, file dup, manifest dup, tab/newline, sha format, commit called, dry-run, O_APPEND, .bak copy, stale-have (dup recheck), log-prefix match, exit-2-on-problems.
SURVIVED (3): (a) flock removed; (b) the missing-trailing-newline repair removed; (c) commit failure exit code (`return 0 if rc==0 else 1` -> `return 0`). None of the three is tested (F3). I did not run a timing test against the flock-less mutant, so whether the lock mutant produces a duplicate row is unverified; by inspection it would (two writers pass the dup check before either writes).

## Findings (non-blocking)

F1 (recovery). Append-then-commit is not idempotent: after a crash or rc 1 from coord-commit.sh the file is dirty and uncommitted, a re-run says "REFUSED (nothing written)" which is wrong and unhelpful. Suggest: when every manifest row is already in the file with the same verdict and note, print "already appended, committing" and run the commit (or a `--commit-only` flag); at minimum print the manual recovery command on rc 1.
F2 (evidence). Section 3: bind the log to the run (db sha and tool sha in the PCCLK line) or document the weakness in the docstring.
F3 (tests/hygiene). Add tests for flock (concurrent writers, same row), the trailing-newline repair, and the commit-failure rc. Smaller points: `.bak` names have second resolution, so concurrent writers in the same second overwrite each other's backup (my 14-process run left 1 .bak); the .bak is taken outside the lock (the printed diff can show another writer's rows); a refusal for a duplicate still leaves a stray .bak file; U+2028, \x0b, \x0c, \x1e, \x85 and NUL pass the note filter (they create phantom keys in the dup set, a self-inflicted refusal only; the NUL goes to disk); no note length cap.

## Not run / unverified
- The real coord-commit.sh behaviour (what it commits, push semantics, whether it commits only the named path) was not run and not read.
- A real signoff.json odb_sha256 field format was not fetched from a record host; the regex `"odb_sha256"\s*:\s*"<64hex>"` is checked only against the fake.
- The flock-less mutant under real concurrency (see above).
- stage1_tally / count_inputs parsing was checked by reading routed_tier.pc_clock_passed on origin/main only (not run against the hub file).

---

# ROUND 2 (delta ee86af77 -> 942fc71b1758b5214812bb21765dfe49809ac29d; full sha verified with gh)

Files now: pcclk_record.py (+246), test_pcclk_record.py (+181), tools/die_plan/pc_clk_check.py (+14/-2). Same method: path-limited archive of the three files, temp COORD_DIR copies that are real repos with a fake coord-commit.sh (add + commit, or exit 1 on demand); the hub file and the real coord-commit.sh were not touched. Tests: 17 passed.

## ROUND 2 VERDICT: APPROVE (non-blocking notes R2-1..R2-4)

## Reproductions (all on copies)

- Retry path: append ok, commit fails -> rc 1 with the recovery line; the file stays dirty. Re-run of the same manifest -> "COMMIT RETRY", commits, file bytes unchanged (no second append). A third run -> refused (PASS already in the file; the unit is committed).
- Re-run when the file has an EXTRA row after the tail, or the manifest note differs (tail differs): not a retry; goes to append and is refused (PASS for a db already in the file), nothing written.
- Inode check: I rotated the file (rename + fresh copy) right after the writer opened it: refused "replaced while locking (inode changed)", rc 2, 0 .bak files. The check compares the opened fd with a stat of the path made microseconds later, so it only catches a rotation in that window; rotation before the open is handled by the open itself (it opens after taking the lock). Fine, but narrow.
- Later-OPEN rule: OPEN after PASS appended (rc 0); NOT-RUN after OPEN appended; PASS after OPEN refused; PASS after PASS refused; OPEN after OPEN refused (same verdict as latest). Empty manifest refused. Matches pc_clock_passed (any non-PASS row removes the unit).
- Forged log, new line format: a hand-typed PCCLK line whose db_sha256 differs from the row's db is refused, even when a "record odb <sha16> copy OK" header names the row's db (the full sha in the line wins). Conflicting PASS and OPEN for one db in the log: refused. A header followed by another '==' line resets: refused.
- Forged log, still accepted (documented in the docstring): a hand-typed line with the RIGHT db_sha256 and verdict; and the old-tool fallback (an old line without db_sha256 preceded by "== x record odb <sha16> copy OK"). The binding is tool-attributed identity, not forgery-proof (no tool sha, no signed receipt). A log naming the wrong db can no longer be passed off.
- Notes: NUL, \x0b, \x0c, \x1e, \x85, U+2028, a lone surrogate, NBSP and U+200B are all refused (isprintable); an accented letter is accepted; a 3 MB note is accepted. Dry-run writes nothing.
- Concurrency with the real flock on .coord.lock: 14 processes (12 distinct rows with 3 KB notes + the same row 3 times), 0.2 s fake commit. Result: 13 rows (old + 12), 0 duplicate keys, all rows 3-column well-formed; the repeated row won once and was refused twice; 12 .bak files, one per real append, none for refusals. Two writers exited 1 on commit: I attribute this to my fake commit script (plain git, no flock, index.lock contention; inferred, their stderr was not read), since the real coord-commit.sh takes the same .coord.lock (flock on fd 9, line 63); their rows were still in the final commit and the tracked file ended clean. With the lock held by another process, the writer waits, then refuses "lock busy" after --lock-timeout (tested with 1 s), file untouched.
- The writer releases the lock before calling coord-commit.sh, so no self-deadlock with coord-commit's own lock.

## pc_clk_check change
check() returns db_sha256 = sha256_file(path) for the same PCCLK_DB path it passed to odb.read_db, and the PCCLK line now includes it. The hash is computed by the tool from the file at that path, in a second open AFTER the odb read: it is not literally the bytes read_db consumed, so a file swapped between the two opens could be mis-attributed (tiny window; the db is a finished artifact). I did NOT run pc_clk_check (needs openroad): unverified beyond reading; the diff adds no test of the new field. The author's re-confirmation of the six hub rows with the identity-printing tool (9c0c6a2e0ddd54a3) was not re-run by me.

## Round 1 survivors
flock removal: now KILLED. newline repair: now KILLED. commit exit code: now KILLED.

## Mutants (my own, 17 on the new code)
Killed (13): flock acquire, newline repair, commit exit code, PASS-after-anything, conflicting verdicts, full-sha binding (prefix fallback), '==' reset, 'copy OK / MATCH' requirement, empty manifest, printable-note filter, retry-on-pending-tail, retry-requires-dirty. (The lock-timeout mutant makes the suite hang, so it is caught only by my timeout; excluded.)
SURVIVED: inode check removed; "same verdict as the db's latest row" refusal removed; record_sha returncode check removed (a failing ssh normally prints no stdout anyway, so low value); write_all short-write loop. My "bak before checks" mutant was malformed (wrote a file not named .bak), so its survival means nothing; by hand a refusal leaves 0 .bak files.

## Notes (non-blocking)
R2-1. The retry path commits the whole file: if someone else's UNREVIEWED rows sit uncommitted before the tail, a re-run of an old manifest commits them too (reproduced: an unverified hand-appended PASS row before the tail was committed by the retry). The test is "file ends with these rows and the file is modified". Suggest also requiring that the committed version equals the file minus the tail. The retry check also runs outside the lock (minor TOCTOU).
R2-2. Add tests for the inode check, the same-as-latest refusal, and the new db_sha256 field of pc_clk_check.
R2-3. Old-tool fallback and hand-typed correct-sha logs remain forgeable by anyone who can write a log; the docstring says so. Accepted risk.
R2-4. .bak-pcclk-* files accumulate untracked in lanes/ (one per append).

## Not run / unverified (round 2)
pc_clk_check itself (openroad); the real coord-commit.sh against the real tree; the author's six-row re-confirmation.
