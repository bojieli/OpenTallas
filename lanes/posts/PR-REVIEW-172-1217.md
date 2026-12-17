# PR-REVIEW-172 (REVIEW-172, Sonnet) -- PR #172 m11-exception-writer, head b0617337bd6d547bddcf922bfb60c361a20a4679

VERDICT: REQUEST-CHANGES (one required change: the M9-FAIL citation is not bound to the M9 kit's own failed GRT run; the admission side, ot_m12_hold.exceptions(), is correct).

## What I ran (path-limited git archive of the head, 237 MB + 12 MB, python 3.12 venv)
- PR tests: 80 passed (test_m11_exception.py + test_ot_m12_hold_1208.py; need physical/common_flow + tools/autopilot in the tree).
- 7 adversarial probes of my own (below), built from the PR's own fixtures/helpers, local fs only.
- 28 mutations (3 of the 5 hold/exceptions ones, 23 tool ones).

## (3) ot_m12_hold.exceptions(): OK
- Real fixture (145 rows: 132 M10, 13 M12, 0 counted-"arm"): exceptions() == set(). A written arm row grants exactly {arm} (test + mine); the 19 legacy names stay HELD through refusal() (test loops all 19).
- Mutations RED: column back to 0->1; drop BOTH layer and arm filter (True); drop the layer filter only is NOT red, see M3.
- Short row cannot crash (len>4 guard) but the guard is untested (M4).

## (2) Rows that should NOT be written but are (all rc 0, APPENDED)
R1 (required) cite is not bound to the M9 kit's failed run. Each of these is accepted:
 a. Path traversal: `--m9-fail-cite <m9kit>/../../../other_arm/gen/<unit>/run/logs/.../5_1_grt.log:N` passes `path.startswith(kit9 + "/")` and reads ANOTHER unit's failing log (m9kit's own log was passing). Repro: probe test_A.
 b. Old run: M9 log = failing run followed by a passing rerun appended; citing the first GRT-0096 line is accepted (only "log newer than M9 config.mk" is checked; the cited run is not the log's last run). probe test_B.
 c. M9 kit that is really M8: M9 log whose `GRT-0021 Max routing layer` is M8 (overflow > 999) accepted: the cited log's GRT-0021 is never compared to M9 (the arm's is). And M9 config.mk with MAX_ROUTING_LAYER=M9 plus `export OT_CONS_SIGNAL_MAX = 8` (effective M8, ot_m12_hold.effective_ceiling) accepted: check_m9 uses top_layer() only. probe test_G, G2.
 d. Cite line that is a comment: `# [INFO GRT-0096] Final congestion report:` accepted (substring test). probe test_H.
 e. CANCEL-DESIGN-FAIL cite: any file path is read (a forged /tmp/x.tsv with host=this host, type=M9 kit basename, time later than M9 config, 5_1_grt, overflow 5000 accepted); the file need not be lanes/CANCEL-DESIGN-FAIL.tsv; the row's unit column (f[1]) is never compared, and "type" is only basename(kit9), so another M9 kit of the same type name on the same host qualifies. probe test_E.
 Fix: resolve the cite with realpath and require it to be the newest 5_1_grt[.tmp].log of kit9 (the one grt_log() picks) and the cited GRT-0096 to be the LAST one in it (or after the last GRT-0021); require that log's last GRT-0021 == M9; use HOLD.effective_ceiling for the M9 kit; require the CANCEL cite file basename CANCEL-DESIGN-FAIL.tsv under the hub lanes dir (or the hub path constant), compare f[1]/unit; reject a cited line that starts with `#`.
R2 (medium) kit-dir token with no gen/: `--kit /x/S81-DSDV-PREFLOOR` (config.mk at that dir) writes unit `S81-DSDV-PREFLOOR`, which judge() then matches as a path component of EVERY kit under it. unit_tokens() excludes GENERIC names but not parents; exceptions()/judge() trust the file. Suggest: refuse a token that is not the arm dir above gen/ or a dir whose basename carries the unit type, and make exceptions() drop GENERIC names so a hand-written "gen M11 ... arm" row cannot admit all (not tested).
Not found: unit with spaces (excluded), arm name colliding with a base unit (DUP refuses; legacy names refused), symlinked exceptions file (realpath, covered by the PR's test).

## (4) Append
- No commit, no git call, no .bak anywhere in the tool (the brief mentioned .bak; there is none: temp file + os.replace; old bytes kept as prefix, duplicate unit refused = idempotent). Hub commit stays with coord-commit.sh.
- flock is on the directory fd; hub-side writers (git checkout, hand edit) do not take it; the RACE re-read before replace covers most of that.
- Mutation `flock -> pass` is GREEN and `RACE re-read -> if False` is GREEN: neither guard has a test (M2).

## (5) Staleness rule
Covered by the PR's tests with the real arm shape (labelled OT_GRT_RESID_BINS after GRT accepted, unlabelled change refused, PLACE_DENSITY labelled refused: mutations of `now != then`, `PROTECTED`, `not snaps` all RED). I did NOT re-run those three cases myself outside the PR's tests. Observation: PROTECTED does not cover routing knobs such as GLOBAL_ROUTE_ARGS / FASTROUTE / GRT_* so a label on those is excused by label alone (COORD policy, noted only).

## (6) Mutations (28; RED unless noted)
GREEN (inert guards, add tests): M1 `if tot is None or tot[0] != ln` -> `tot is None` (cite pointing into a different table); M2 flock removed; RACE re-read removed; M3 layer filter `r[1] in ("M10","M11")` dropped in exceptions() (an arm row with layer M12 would grant); M4 `len(r) > 4` dropped.
RED: column 0->1; drop both filters; M9 overflow gate (2 variants); host/type, stage, mtime-after-config (2), density, macro sha, M9 layer, PROTECTED, now!=then, no snapshot, DUP, unit token, macro newer than log, GRT-0021 layer, cite-line text, DESIGN-FAIL text, is_stack13, newest log choice.

## Not run
Real kits on epyc7/epyc14 (no dry run), real hub TSV, concurrent two-process append, the RACE window.

Cleanup: /home/ubuntu/.claude/jobs/7fb75b18/tmp/review-172/ deleted at the end. Nothing merged, pushed or commented.

---
# ROUND 2 -- head 5b408b9569cfa35b16507808a7fa34fe40ff7ab0 (delta vs b0617337)

VERDICT: APPROVE (no blocking finding; two notes below).

Ran: PR tests 99 passed (path-limited archive, py3.12). Own probes (local fs, PR fixtures), 20 mutations.

## Round-1 attacks re-run (all refused now)
1. Traversal `<m9>/../../../other_arm/...`: REFUSED (M9-FAIL, realpath outside the M9 kit). Also a symlink inside the kit to another kit's log: REFUSED.
2. Failing run then passing rerun in one log, citing the first: REFUSED ("not the log's LAST GRT-0096"). Newer passing log in another run dir: REFUSED (not the newest GRT log). Control: failing run LAST in the log is accepted (rc 0), so the rule is not over-strict.
3. Cited log with last GRT-0021 M8, or an M8 line appended after the report: REFUSED. M9 config with `OT_CONS_SIGNAL_MAX=M8` / `:= M8` / `?= M8` (override export): REFUSED (M9-PAIR, effective_ceiling).
4. Cite line `# [INFO ...]`, ` [INFO ...]`, `//[INFO ...]`: REFUSED (is_cong = startswith).
5. Forged CANCEL file outside the hub: REFUSED (realpath not in HUB_CANCEL). Forged row INSIDE a hub-shaped file with a unit that has no ot-status record: REFUSED (bind_unit: needs a status record whose unit matches and whose cmd names the M9 kit dir and --hosts host).
Broad token: `--kit .../S81-DSDV-PREFLOOR` (no gen/): REFUSED (UNIT). exceptions() with rows gen, S81-DSDV-PREFLOOR, DIE-QC, "a b", a/b, claude: none granted (granted only ok_arm, scratch, x).

## Previously inert guards, now covered (mutation goes RED)
flock removed; RACE re-read removed; `len(r) > 4`; layer filter `r[1] in (M10,M11)`; grantable(); plus new guards: last-GRT-0096, realpath-in-kit, newest-log, last GRT-0021 == M9, eff != 9, is_cong, hub-file realpath, bind_unit and its kit/host match, `not tokens`, gate, density, PROTECTED, now!=then (20 mutations, all RED; one pattern gone because the `tot[0] != ln` test was refactored away: is_cong + grt_total(ln-1) make it structural).
Staleness (labelled OT_GRT_RESID_BINS accepted; unlabelled routing change refused; labelled PLACE_DENSITY refused) and the arm/M9 density mismatch (real t6 pair 0.5 vs 0.2 refused): covered by tests in the 99 that pass, and the density / PROTECTED / now!=then mutants are RED. I did not re-run the three staleness cases with my own fixtures this round.

## Notes (non-blocking)
- `OT_CONS_SIGNAL_MAX = 8` (no M) is not seen as a cap, by the tool or by ot_m12_hold itself (CONS_SIGNAL requires `M<n>`): consistent with the hold, but a kit using that spelling is judged as uncapped. Not in this PR's scope.
- bind_unit and the hub CANCEL path trust `~/.local/state/ot-status/*.json` and the hub file on the host running the tool; anyone able to write both could still forge a pair. Acceptable (same trust as the TSV).
- Still not run: real epyc7/epyc14 kits, real hub TSV, two-process concurrent append.
Nothing merged, pushed or commented.
