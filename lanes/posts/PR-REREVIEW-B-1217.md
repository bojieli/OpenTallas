# PR-REREVIEW-B 1217 (lane RE-REVIEW-B, Sonnet) -- die_plan / KV plan, seven fixed PRs

Nothing merged, pushed, commented. Work in isolated `git archive` extractions of each head (tools, physical/common_flow,
schemas, testdata, plus the four plan artefacts for #88/#93) under /home/ubuntu/.claude/jobs/7fb75b18/tmp/rereview-B/<N>.x
(clone with alternates to the shared object store; no checkout of the repo; no run inside /home/ubuntu/OpenTallas).
Python 3.10.12, numpy 2.2.6, system pytest. Heads re-read at start: all seven match the shas given (none moved).
Mutation harness: one exact-count source replacement, pytest -x, restore, __pycache__ wiped (mut.py, specs spec*.json beside this file).

| PR | head | verdict | reason | mutations red/applied |
|---|---|---|---|---|
| 88 | f10b37c38c75 | APPROVE | stripping the stamp now goes red (reproduced); all 10 tools covered (2 behavioural, 10 AST); artefact filename-sha test live | 15/15 (+ a wrongly named artefact copy goes red) |
| 93 | 007e1e241bbc | REQUEST-CHANGES (small, test-only) | qc_s1_reach `n=` and `slots=` are not pinned: fixture has 0 moved / 0 slots, so replacing the real count by 0 stays green | 13/15 |
| 85 | 450653c8ad1c | REQUEST-CHANGES (small, test-only) | two-MACRO case now fixed; but the CLI hop `form --require-cuts` -> `form(require_cuts=)` is untested: drop `a.require_cuts` from the call and all 33 tests stay green while the CLI publishes a cut-blind view (rc 0) | 12/13 |
| 89 | c8a57d0b4eef | REQUEST-CHANGES (small, test-only) | `viol += brv` / SystemExit wiring now fixed and pinned; new hole: the uniform (no-cuts) branch of shift_type, `if held: _ring_release(...)`, is untested: delete it and 52 pass while every landing band/collector source of a uniformly shifted type vanishes (reproduced) | 14/16 (other green: contract key-order restore, cosmetic) |
| 92 | 1ba9d8265ea5 | APPROVE (one follow-up noted) | tier miscount fixed (claimed COPY/SPLIT now counted under copy/split, reproduced); clean plan prints a size-bearing summary | 14/15 (green: copy-side zero-area FAIL line) |
| 109 | b86b0c9ebfe3 | APPROVE | `--out` same path / symlink / hard link / `sub/../p` refuses rc 2, plan sha unchanged, no receipt; `if stray:` now pinned | 14/14 (13 + the two-site no-selection guard) |
| 116 | 2609965d2fc2 | APPROVE | col_occupancy.check_keys accepts the repaired plan (second-copy key registered); out==input refused (path/symlink/hard link, subprocess end-to-end); refusal writes nothing; --allow-partial writes, exits 1, receipt partial:true | 18/18 |

## Merge order / combined suites (throwaway merges via plumbing in a scratch clone, never pushed)
- main 041352ec29a + #88 + #93: merged with no conflict (#93 sits on #88's old head bab4c689300, so #88's new commit f10b37c is not in #93; merging #88 first then #93 is clean). 117 passed (plan_prov*, drop_dead, fit_phy, qc_s1_reach, the ten converted tools' own suites).
- main + #85: no conflict; 47 passed (the three #85 files + test_abstract_exact_cuts).
- main + all seven (88, 93, 85, 89, 92, 109, 116 in that order): no conflict, no file touched by two PRs; 340 passed over 19 files (all seven PRs' suites + test_plan_advisory + col_occupancy*).
- UNVERIFIED: a wider run of ~177 die_plan test files against main vs the stack was started and stopped. One of them spawns fleet tooling (ot-fleet-hold on /srv/opentallas-scratch3 paths) and hung; I killed it (my own pids only; the spawned hold process was already gone). No broader regression comparison exists.

## Per PR

### #88 f10b37c38c75
- Earlier finding "stripping the stamp stays green" reproduced as fixed: `ft_hop_fix` stamp -> `pass` red (integration test drives main); stamping `a.out` red; same for reset_long_hops (driven), and nudge, throat, channel_route, seam, reach_fix, add_station, core_pins_orient, core_face_repin (AST test asserts one PROV.stamp over the input arg that is read).
- plan_prov: zero-size check, SHA width, argv truncation, history keep all red.
- Artefacts: the four committed .json.gz pass the filename-sha test; a copy named with a wrong 12-hex suffix goes red.
- 99 tests over the ten tools' own suites + prov suites pass.

### #93 007e1e241bbc
- Mutations red: qc stamp stripped, argv dropped, stamp of a.out, argv fallback to sys.argv, drop_dead input/n, fit_phy prior/changed-guard/input, KEEP, whitespace collapse, field truncation, n=0 recorded.
- GREEN (defect): qc_s1_reach `n=sum(...)` -> `n=0` and `slots=len(changed)` -> `slots=0`. test_qc_s1_reach stubs scan so moved=0, slots=0; the test asserts ` n=0 slots=0 `. The PR claims the counts the old prose carried are preserved; nothing proves it for qc_s1_reach. Fix: one fixture with a non-zero resite.
- Base note: PR base branch moved (f10b37c); #93 still on bab4c68. Merge order #88 then #93 is clean (above).

### #85 450653c8ad1c
- Repro: two-MACRO LEF, core cut-blind, sibling declares V4/V5 OBS: cut_lint now flags {V4,V5} (was {}); `existing_cut_obs` is first-macro scoped; deleting the `if seen: break` goes red.
- Other formerly untested pieces now pinned and red when broken: abstract_via_obs (REFUSED branch, cut_missing, cut_obs_error, NA when receipt absent), registration in lint(), kit_wave FLOW row, gen_phys `--require-cuts` text/ordering test.
- GREEN (defect): in abstract_exact.main(), `form(..., a.pin_stack, a.cuts, a.require_cuts)` -> without `a.require_cuts`: 33 passed. Reproduced end to end with a small subprocess script: `abstract_exact.py form ... --require-cuts` with no --cuts returns rc 2 and no output on the head; with the argument dropped it returns rc 0 and writes the cut-blind view. gen_phys relies on exactly this CLI path. Fix: one subprocess/`main(["form",... "--require-cuts"])` test expecting 2.
- Still true (not a regression, not a blocker): one receipt path is reused for every LEF in the gen_phys loop (last wins); on rc 2 the shell restores the blanket view and only the (now tested) lint stands.
- main merged into it: m85+main is conflict-free, 47 passed.

### #89 c8a57d0b4eef
- Earlier finding fixed: removing `viol += brv` and the `if viol: raise SystemExit` both red (test drives main() with a stubbed gate; unstubbed zero-band path too).
- Red: rigid width, low-edge anchor, window-vs-pin-vs-uniform dispatch, stretch refusal, AREA_TOL, areas==0, pin snapshot alias, rects_um, pin sub-key, monitor pin fallback, replica conflict, base_windows.
- GREEN (defect): `if held: _ring_release(...)` in the uniform branch of shift_type. Repro (uni.py): uniform shift_type on a type with bands + collector_local_sources + pins: real head returns the contract with bands moved +10; with the release removed the contract is `{'pins': [...]}` only, bands and collector_local_sources silently gone; test suite still 52 passed. Production code is correct; this is the path every non-cut grown type takes in shifted_base, so it should be pinned. Also green: `_ring_release` key-order restore (cosmetic).
- 52 passed.

### #92 1ba9d8265ea5
- Repro of the old bug (record with a CLAIM key plus split): now `split on-a-record-that-claims-repair` and the summary counts it under "two copies disagree" (previously misfiled as anchor). 15 mutations incl. the claim-suffix strip: 14 red.
- Behaviour change: a clean plan now prints one summary line carrying the size examined (checked; test pins it). Sane.
- Follow-up (not blocking, pre-existing mechanism): plan_advisory._norm caps each check at 25 lines and the summary is the LAST line, so with >25 findings the default run replaces it by "... N more line(s) (plan_advisory.py --checks NAME for all)"; I reproduced 81 lines -> 26, summary dropped. The message is also misleading: all lines need `--all`, not `--checks NAME`. On C5 (hundreds of findings) the tier counts are visible only with --all; emitting the summary first would fix it.

### #109 b86b0c9ebfe3
- `apply P --out P`, symlink to P, hard link to P, `sub/../p.json`: rc 2, plan sha unchanged, no receipt written (tests assert; `_same_file` -> abspath compare goes red on symlink/hard link; guard deletion red; OSError->True red).
- `if stray:` backstop now has a test and goes red. XY/TAP/PORT refusals, TOL, all-refused-writes-nothing, no-selection, empty input, fullmatch, ALREADY-AGREES, pristine-for-write: red.
- 41 passed.

### #116 2609965d2fc2
- Original failing case: repaired plan passes `col_occupancy.check_keys` (input control + writer output), and a test asserts every key the writer adds is registered; removing either registration (bands/* or collector_local_sources[]/band/) goes red.
- CLI (subprocess end to end): out==input, symlink and hard link refuse (rc 2, sha unchanged, no receipt); a run with any refused band exits 1 and writes neither plan nor receipt; `--allow-partial` writes the repaired bands, still exits 1, receipt `"partial": true`. Behaviour is sane and deliberate: a default run over the 26-repaired / 43-refused census would now produce no plan, so the operator must pass --allow-partial knowingly.
- The earlier inert zero-area refusal is now red. 63 passed.
- Not run: the 26/43 census on a real plan of record (no plan available to me): unverified.

## Not verified
- No OpenROAD/real-kit run; CI does not run tools/die_plan. All numbers are local pytest runs on extractions.
- #89's "213 bad bands / 1,471 bands at 1.0x" and #116's census counts: PR-body claims, unverified.
- Wide die_plan regression comparison (see above): not completed.

---
# ROUND 2 (COORD message: #88/#92/#109/#116 merged; author pushed the three test-only fixes)
Heads verified with gh: #93 f67b239ff9e9 (base now main), #85 71b296257ac4, #89 3a58508bef73. Isolated archive extractions
(no sparse checkout), python 3.10.12.

| PR | head | verdict | evidence |
|---|---|---|---|
| 93 | f67b239ff9e9 | APPROVE | main is an ancestor (0 commits behind current main, 6 ahead); diff vs main is exactly the 8 group (b) files; the 15 lines removed from plan_prov.py / 8 from test_plan_prov.py are only the old group (a) KEEP=1000 / note / stamp / budget-test lines that group (b) replaces (superset kept; #88's integration test and the 4 artefacts present); 119 passed (prov, drop_dead, fit_phy, qc_s1_reach, ten converted tools' suites). Survivors now red: qc `n=0` and `slots=0` both fail test_the_stamp_records_the_nonzero_counts_it_acted_on. Fresh: qc stamp strip, added_cycles, dd n, fit domains, KEEP red. 7/7 applied red (one limit_um mutation skipped: pattern occurs twice, not retried). |
| 85 | 71b296257ac4 | APPROVE | 50 passed. Survivor (a.require_cuts dropped from the CLI call) now red: test_cli_form_require_cuts_refuses_a_cut_blind_view_with_rc_2. Fresh: flag store_true->store_false, CLI return code swallowed, require_cuts refusal, first-macro break, post-condition: all red. 6/6. Merges onto current main (14 behind) with 0 unmerged paths. |
| 89 | 3a58508bef73 | APPROVE | 54 passed. Survivor (delete uniform-branch _ring_release) now red: test_the_no_cuts_path_keeps_and_rigidly_moves_every_ring_record. Fresh: dx sign, key-order restore, rects_um, collector_local_sources hold, window dispatch: red. 6/7; the one green (passing windows=None into the uniform release) is an equivalent mutant: a uniform shift is a pure translation, so window/pin/uniform dispatch give the same displacement. Merges onto current main (41 behind) with 0 unmerged paths. |

#93 against current main: main is its ancestor, so it merges trivially; #88/#92/#109/#116 are already in main, nothing further to stack.
Not run: the wider die_plan regression comparison (see above), unchanged.
