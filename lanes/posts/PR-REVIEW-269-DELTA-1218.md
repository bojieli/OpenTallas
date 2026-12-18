# Delta review: #269 (new head) (12-18)

Read-only; synthetic data; nothing merged, pushed, commented or published.

## Head (gh + forced fetch)
#269 799b8371f1c3fceae808fc7bc8f0c58c57bd8982 (OPEN; base = main 0c93cb6e41ac732c19300c6e960d908338bbb294, which includes #270; files count_inputs.py, hub_coord.py, tally_marks.py, test_stage1_tally.py).

## What ran
Path-limited archive of tools/autopilot + deps at the head, scratch dir (deleted). Head: tally_marks + stage1_tally + routed_tier + hub_coord + count_hourly + stage1_alias = 410 passed, 0 failed (main's red test is gone with #270). Attack tests through the reader and through real S.write; 22 mutants (my 16 applicable earlier ones + 6 new).

## The three fixes
1. ASCII-only integers: CONFIRMED. All three integer cells are taken from the RAW (unstripped) split and must match [0-9]+ with re.ASCII. I tried 15 shapes in each of the three positions (superscript two and one, Arabic-Indic, fullwidth, '1_0', ' 5', '5 ', '+5', '5.0', '-5', '0x5', '5e1', '', zero-width space, a lone tab): none raised, and none marked except the cases that are plain ASCII digits. Mutants "isdigit instead of ASCII regex" (the crash), "re.ASCII dropped", "integers stripped" all RED.
2. Non-numeric markers_after: covered (mutant "markers_after not checked" now RED; the earlier survivor is dead).
3. Zero re-measure: works as described. A zero row (new_m5_spacing 0, '000' too) of the same sha removes an earlier mark; zero then mark re-marks; a zero row of another sha clears nothing; mark 5 then mark 7 shows 7; comments, blank and whitespace-only lines between rows do not matter; a zero row that is itself malformed (blank measured_by, non-ASCII zero, upper-case sha) clears nothing; a CRLF zero row clears; zero-only and mark-then-zero files publish byte-identically to no file (every file in lanes/), a plain mark changes the expected seven files. Mutants "zero does not clear" and "zero clears every sha" RED. Zero rows are no longer counted malformed.
4. Sha-only binding is documented in the docstring and (as before) a row naming another die/unit with the same sha clears or marks that sha.

## Attacks on the supersede rule
- File order as time order: the reader has no time column, so correctness rests on the writer appending in time order. I cannot inspect the writer (KV-PV-STRAP is not in this repo; the file does not exist yet on the hub; the KV-PV-STRAP.md post does not describe it). If the writer ever rewrites or sorts the file (by unit, by sha) an old zero row after a newer mark row silently clears a real mark; I demonstrated "zero row first, mark second" re-marks (right) but "mark first, zero second" clears regardless of when each was measured. Recommendation: add a measured_at column (or take the max of it per sha) so order is data, not file position; failing that, state in the file header that rows are append-only.
- Duplicates: later row wins, both for count and for text; a duplicate of the same marking row is harmless.
- Zero row first then a mark row: marked (correct, latest wins).
- Hostile or hand-edited zero row: ANY well-formed zero row clears a mark, with any measured_by ("someone"), and nothing cross-checks markers_before/markers_after (a row "before 2562, after 2600, new 0" clears). So the trust model is: whoever can write lanes/evidence/KV-TRIM-SPACING.tsv can clear the mark, and the effect is a CLEANER count (the dangerous direction; marks are the strictness side). Same trust as the other hand-written evidence ledgers (COUNTED-BYTES-GONE etc.), and the file is committed via count_inputs.INPUTS so a clearing edit is a visible git change, but it is a bypass in kind. Suggest at least: a zero row must have markers_after <= markers_before (internal consistency) and measured_by must match a known tool token; or keep zero-clearing only for rows that name the same unit/die as the marking row.
- A partially written (truncated) last line is malformed and ignored: a truncated marking row means no mark for that moment (lenient), a truncated zero row clears nothing (strict). A writer should append whole lines atomically.
- Publish path byte-compare: see item 3; the file is optional and absent = nothing marks.

## Mutants (22): 21 killed, 1 survived
All 16 earlier applicable mutants RED (positive count required, sha case, measured_by, markers_before/after, sha length, malformed logged, drc_state, fail-before-trim ordering, MARK_COL, mark class, mark applied, sha-bound, OPTIONAL ledger, count input, class fix) and the 5 new ones above plus "first row of a sha wins" -- which SURVIVES: no test has two MARKING rows of the same sha with different counts (mark 5 then mark 7). Low (text only); one assertion.

## Findings, ranked (none blocking)
1. (MEDIUM, design) Zero-row supersede is a clearing bypass for anyone who can write the file and depends on file order as time (above). Add a time column or an internal-consistency check before relying on it for sign-off.
2. (LOW) Add the mark->mark (different count) assertion (the surviving mutant).
3. (INFO) Out-of-repo writer not inspected.

## Verdict
#269 799b8371f1c3fceae808fc7bc8f0c58c57bd8982: APPROVE (findings 1-2 are follow-ups; finding 1 should be answered by COORD/KV-PV-STRAP before the first real row is written).
