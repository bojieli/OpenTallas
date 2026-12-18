# PR-REVIEW-243-DELTA-1218: delta review of PR #243, head fa60dde51e6b9056f0a76bed2c2424c4cee8b4a8 (OPEN)

## VERDICT: APPROVE
All 7 earlier findings are fixed in the diff (244f2cc..fa60dde) and in the tests. 65 tests pass (3 GRT suites).

## Findings status
1. Wrong reason: fixed. ot_m12_hold records `final_odb_why` per cause (symlink / absent / older than log / changed while hashed); the hub prints it; old records print "no reason recorded". Mutating each cause is red.
2. Symlinked CHECKED.json has its own reason; log symlink and db symlink are split too. Red when mutated.
3. Tests cover every reason branch and the err file; 31 mutants, 29 red, 2 survive (both benign, below).
4. Silent case: probe `else:` and a default text in grt_layer_row; kitless and old-probe records now print a line. Red when reverted.
5. Cap 1800 s and stat-failure fallback to 60 s: present and tested; cap_off and cap_2x red.
6. mktemp stderr file: fixed-name mutant red (symlink or dir at the old name is harmless).
7. Docstring fixed.

## Mutants against the new head (31)
The 20 earlier ones (adapted to the new text) are all KILLED; the 7 round-1 survivors are now killed.
New and killed: why_absent_wrong, why_older_dropped, why_symlink_dropped, why_changed_dropped, older_cmp_flip, cap_off, cap_2x, mktemp_fixed_name, no_reason_default_dropped, kit_less_silent.
SURVIVED (2): stat_guard_off (dropping `[ "$LS" -ge 0 ]`: `LS=$(stat ...) &&` already guards a failing stat; near-equivalent) and mktemp_fallback_noerr (a no-op mutant, equivalent).

## Leftover-mutation check
Diff 244f2cc..fa60dde shows only the intended hunks in grt183_make.sh, auto_export.py, grt_layer_table.py, ot_m12_hold.py and the tests; the race guards (`before == snapshot()`, `samestat`) are intact. Added lines of the whole PR diff (gh pr diff 243) grepped for my mutation tokens (if False, and False, if True, elif False, = 125, 20000000000, || true, LT=$((0): none. The claim that a killed run left a mutation, later restored, is consistent with the final state: no leftover found.

## Minor, non-blocking
- mktemp leaves one grt_layer_check.err.XXXXXX per run in $W (empty files accumulate on reruns); the /dev/null fallback prints "(stderr in /dev/null)".

## Post check
PR-REVIEW-243-1218.md is on intel2 (6218 bytes, Dec 18 06:05).

Ran: 65 tests, 31 mutants, diff and token check. Not run: real export drain, real kit.
