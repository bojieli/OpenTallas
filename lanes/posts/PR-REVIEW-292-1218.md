# Review: #292 waiver_append (SDC provenance waiver ledger tool) (12-18)

Read-only. Working copy: one scratch dir (deleted at the end). The hub ledger was only READ over ssh (live bytes, the commit before 420729dbee8, and the lane's rows file); nothing was written to the hub or to any live path.

Head 3451cafe38a9d2ecbf5fc924e21dad394272421a (gh + forced fetch; OPEN; branch claude/waiver-append-1218; files tools/fleet/waiver_append.py +254, tools/fleet/test_waiver_append.py +312; base main 3bffba8b). VERDICT: APPROVE, with two requests I would want done before lanes run --write against the hub (findings 1 and 2).

## What ran
- The author's 54 tests: 54 passed. 23 mutants of my own (list below): all KILLED.
- Replay and read-back on temp copies of the REAL ledger. The two files named in the sign-off rows (sdc_path on epyc, the drc_truth result.json on epyc14) do not exist on this host, so for these replays I stubbed only the file-existence/hash lookups; everything else is the tool's real code.
  - Replay: the two w457/w517 rows of commit 420729dbee81 appended with --write onto the ledger as of the commit before (15 lines, 7582 bytes): the result equals the live ledger BYTE FOR BYTE (9177 bytes, same sha256). Live equals before + exactly the rows file (1595 bytes, 2 lines); the old bytes are untouched.
  - Duplicates: re-appending each of the 15 live rows (including the three 12-17 rows) is refused as "already in the ledger" (15 of 15); the live copy and its directory are unchanged except the lock file.
  - Read-back: tools/die_plan/signoff.sdc_waiver_rows gives the same 15 rows for the replayed ledger and for the live bytes.

## drc_truth convention (from the live rows)
The 16-hex id is the first 16 hex digits of the sha256 of the unit's drc_truth.v1 JSON file `<run dir>/pa1/ver/truth/result.json` (the OPS-LANE post says "16 hex of drc_truth.v1 json"). Verified by hashing on epyc14: c7bf8d82ad6c204e is /srv/opentallas-scratch{,2}/claude/QC-DRC-REPAIR2/sle_cland_w457_e_s9/pa1/ver/truth/result.json and e81da2e4ed04efec is .../QC-DRC-REPAIR2/sle_cland_w517_n_s10_2/pa1/ver/truth/result.json. They are NOT in the SIGN-QC-HEAD-R2 directories, and the file is called result.json, not the id. So find_truth (non-recursive, name prefix OR content sha prefix) works only when --truth-dir names that exact `.../pa1/ver/truth` directory, on the host that holds it (epyc14), while the ledger default is the hub's ~/coord (intel2): the operator needs both on one machine. Worth one line in the tool's docstring.

## Failure paths
- Simulated crash inside verify with a non-Refused exception: the ledger is NOT put back; it keeps the appended rows (= original + rows), .bak holds the original. Only Refused triggers the restore.
- Failure of the append write itself (disk full simulated by a half write that raises OSError): a 391-byte half row stays on the ledger with no trailing newline, nothing is restored (the restore wraps verify only), and the next run cannot repair it: re-adding the same row is refused as a duplicate (the half row already carries unit and odb sha), and any other valid row appended later adds a newline after it, making the truncated line a permanent malformed row. See finding 1.
- Concurrent writers (threads, writer 1 slowed inside the lock): same row: first ok, second waits and then refused as duplicate, exactly one row in the ledger; different rows: both appended, in order, no loss. The lock is flock on <ledger>.lock, so it only serialises users of this tool; a hand edit or the old lane-local tool is not excluded.
- Ledger without a final newline: the tool inserts exactly one newline, old bytes kept. A truncated (partial) last line is left as is and the new row is appended after a newline (the partial line becomes permanent). CRLF ledger: accepted (header compared via splitlines) and the LF rows make mixed endings. BOM ledger: refused (header mismatch). Non-UTF-8 ledger or a missing ledger path: uncaught UnicodeDecodeError / FileNotFoundError traceback before anything is written. A ledger containing a malformed row (extra tab) does not block appending.
- Rows file: CRLF is normalised by read_text (rows written with LF); BOM -> refused (unit not a name); comment line -> refused (1 column); empty -> refused; --commit without --write -> usage error (exit 2).

## Guards at the edges
control_delta_ps: 5.00, 5.0, 5, -5.00, 4.999999999, 1e-1, 5e0 accepted; 5.01, -5.01, 5.000000001, 1e2, nan, NaN, inf, -inf, 0x5, empty, " 5", "5 " refused. Unicode in owner_quote (accents, CJK, emoji, an em dash) and shell characters accepted and written verbatim (UTF-8); leading no-break space or a trailing CR refused (surrounding-whitespace rule); a trailing zero-width space is accepted. Date: impossible date and full-width digits refused, a future date (2099-01-01) accepted. Upper-case sha refused. Python float syntax is accepted in numeric cells: "0_5" (=5), "+5.0", "05.00" and even the Arabic-Indic digit "٣" pass the number check (signoff's reader does not use these numeric columns, so only the audit text is odd).

## Findings, ranked
1. (MEDIUM) The restore from .bak covers only a Refused from verify. Any other exception after the append starts (write error, OSError, KeyboardInterrupt, a non-UTF-8 decode inside verify) leaves the ledger changed, possibly with a half row, and the tool then refuses to fix it. Wrap append+verify in try/except BaseException with the same os.replace from .bak (or write to a temp copy and os.replace under the lock).
2. (MEDIUM) The ledger path is not guarded: the default is ~/coord/lanes/SDC-PROVENANCE-WAIVER.tsv, i.e. the live hub ledger on any host that has that path; `--ledger` accepts any path; with --write the absolute path is printed only AFTER the append ("backup <path>"), never before, and no check says "this is the hub ledger". Print "LEDGER <abs path> (hub ledger: yes/no)" before the lock and require an explicit flag (or a typed-in path) when the target is under ~/coord/lanes.
3. (LOW) When coord-commit.sh fails after a successful append the tool prints "REFUSED, nothing appended: ... (rows are appended, uncommitted)" and exits 2 like a refusal; contradictory text, and a caller cannot tell "nothing written" from "written, not committed". Use a distinct exit code and message.
4. (LOW) <ledger>.lock and <ledger>.bak-waiver-<time>-<pid> files accumulate in coord/lanes (untracked); say so or clean the lock.
5. (LOW) Number/date strictness as listed above (float syntax, non-ASCII digits, future dates); CRLF ledger and raw tracebacks for a non-UTF-8 or missing ledger.
6. (INFO) The ledger header comment still says "rows written by COORD only"; the PR leaves that decision to COORD (as it states).

## My mutants (23, all killed)
threshold >= / no abs / 5.5; isfinite dropped; duplicate key ignoring the odb sha; ledger and batch duplicate checks dropped; sdc sha mismatch accepted; odb sha length relaxed; truth-file existence not required; header check dropped; restore-on-failure removed; verify old-bytes and appended-bytes checks dropped; missing-newline fix dropped; flock dropped; commit allowed without --write; re-validation under the lock dropped; dry run writing a .bak; date check dropped; surrounding whitespace allowed; column count not enforced; relative sdc_path accepted; overlay numeric check dropped.

## Verdict
#292 3451cafe38a9d2ecbf5fc924e21dad394272421a: APPROVE (findings 1 and 2 before lanes use --write on the hub).
