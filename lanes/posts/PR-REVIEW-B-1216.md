# PR-REVIEW-B 1216 (lane PR-REVIEW-B, Sonnet) -- batch B, die_plan / KV plan

Nothing merged, pushed, commented or stopped. All work in isolated extractions of each PR head under
/home/ubuntu/.claude/jobs/7fb75b18/tmp/review-B/p<N>/ (git archive of the PR head, tools/die_plan *.py/*.tcl + tools/*.py,
plus main d53c9045 for physical/common_flow, tools/autopilot, tools/die_trial, examples, schema). Python 3.10.12.
CI does not run tools/die_plan; every number below is a local run. Head shas were re-read at the end: none moved.
Mutation harness: one exact-count source replacement, pytest, restore, __pycache__ wiped before and after (a stale .pyc
from a same-size mutation briefly produced a false red in #89; discovered and fixed, all numbers below are from the fixed harness).

| PR | head sha | verdict | one-line reason | mutations (red/applied) | changes behaviour on a running host before promotion? | ordering |
|---|---|---|---|---|---|---|
| 85 | 8c2a378409a8 | REQUEST-CHANGES | earlier freeze findings NOT fixed (head unchanged since 13:04, comment 14:05): cut_lint is not macro-scoped (reproduced: two-MACRO LEF, core cut-blind, sibling has a V4 OBS -> PASS); kit_gen_lint.abstract_via_obs, kit_wave row, gen_phys --require-cuts wiring have no test | 5/6 red on abstract_exact guards; gen_phys `--require-cuts` deletion GREEN (inert); abstract_via_obs: no test names it (grep) | no | land the macro-scope fix with #113's fixture; #113's two scope tests will then need a deliberate update |
| 88 | bab4c6893000 | REQUEST-CHANGES | earlier freeze findings NOT fixed (head unchanged since 13:04, comment 14:03): the 91-test set cannot tell a stamped note from none; the title claim (plan pin resolves to a committed artefact) has no check | 0/2 red on the integration (strip ft_hop_fix stamp: 91 passed; stamp the output instead of the input: 91 passed). plan_prov library 27 tests pass (not re-mutated by me) | no | merge BEFORE #93 |
| 89 | 63d37bc7a005 | REQUEST-CHANGES (minor) | frame_shift guards are well pinned; but the gate WIRING `viol += brv` (the only thing that makes the area gate refuse) is inert, so "the gate refuses" is true of band_reach_gate() only | 12/14 red (inert: `viol += brv` removed -> 49 passed; `if viol: raise SystemExit` -> 49 passed) | no | none |
| 92 | a457faa22f05 | REQUEST-CHANGES (minor, advisory-only code) | tier classifier misfiles every "-CLAIMED" COPY and SPLIT finding as tier "anchor" (reproduced), so the summary under-counts copy/split exactly on records that claim a repair | 9/9 red | no | none; #116 cites this gate as acceptance evidence |
| 93 | ebbfd324c1ce | BLOCKED-ON #88 | stacked on #88 branch; own work is sound but qc_s1_reach.py stamp has no test (PR admits it) and records no argv | 6/7 red (qc_s1_reach n= mutation GREEN) | no | after #88 |
| 109 | f439616bcfc8 | REQUEST-CHANGES (small) | `apply --out` equal to the input plan overwrites the plan of record in place (reproduced: rc 0, sha changed); also the stray-artifact backstop is inert | 9/11 red (inert: `if stray:`; 1 equivalent mutant, xy_um) | no | none |
| 111 | 905f259e626f | APPROVE with one unverified risk | cap, escalation line, orfs_hold_mm matcher, shell sed all pinned | 7/8 red (only inert: None/False handling of the budget key, equivalent for False) | no (changes the NEXT kit generated, not a running job) | none |
| 112 | 2bde67457dd9 | APPROVE | invariant asserts are live; the loss of coverage is priced in the PR body and accurate | 9/9 red | no | none |
| 113 | 744c309bd779 | APPROVE | fixture builds two MACROs, tests pin today's scope and say so | 3/3 red | no | merge before the #85 fix |
| 114 | c11c2475fed6 | APPROVE | named test of the shipped value goes red at 0 and 2 | 2/2 red | no | none |
| 116 | 0f4744c91278 | REQUEST-CHANGES | the repaired plan trips col_occupancy.UnmodelledKey: anchor_hard_bands writes `band_anchored_from_um` into collector_local_sources[]/band, which the PR did not register (reproduced); CLI --out may equal the input (reproduced) | 17/18 red (inert: zero-area band refusal) | no | independent of #92 code; uses it as evidence |

## Notes per PR

### #85 (8c2a378409a8)
- Reproduced the shipped defect from the freeze comment on the PR head: `cut_lint(BLANKET + a second MACRO that declares a V4 OBS, {"V4":[pin cut]})` returns `{}`; the single-MACRO view returns `{'V4': {'core_selected': 1, 'view_obs': 0}}`. Examined: one core, one sibling.
- The PR's own 27 tests (13 new + 14 #31) pass; the in-process guards are live (require_cuts refusal, post-condition, lint compare, CLI exit code, all red).
- Not fixed since the freeze: abstract_via_obs (kit_gen_lint) has no test; I called it by hand on five receipts: it returns an error for `cut_missing`, for a `--require-cuts` refusal, and returns `[]` for a refusal with another reason, and `([], False)` when the receipt is absent. Absent receipt = "nothing to check" and "step never ran" are the same NA (the exact vacuous-check shape). It never reads `cut_obs_added`.
- gen_phys: deleting `AC="$AC --require-cuts"` leaves test_abstract_via_fidelity + test_dpl_legalizer green (23 passed).
- Behaviour read from the shell: on rc 2 the flow does `cp "$L.blanket" "$L"` and does not fold `ar` into `rc`, so a refused form still leaves the cut-blind blanket view in the kit; only the kit lint stands between that and a bound view, and the lint is untested. One receipt path is also reused for every LEF in the loop (last wins).
- Plan-of-record safety: no plan record written by this PR.

### #88
- Verified: the four committed .json.gz artefacts decompress to content whose sha256 prefix equals the filename suffix (7180415f8a94, 5974a7f6a577, 33aebeb712b4, 24ed59fea755). That is a check I ran once by hand; nothing in the PR runs it.
- Reproduced the freeze finding: baseline 91 passed on the PR's cited 12-file set; replacing the ft_hop_fix stamp with `pass` -> 91 passed; stamping `a.out` instead of `a.plan` -> 91 passed. The conversion of ten tools is covered by no assertion.
- Head has not moved since the freeze comment (13:04 commit, 14:03 comment).

### #89 (63d37bc7a005)
- frame_shift: mutating window lookup, per-x fallback, rigid_window, pin anchor, pin snapshot (alias instead of copy), window anchor low edge, ring translate, walker depth, windows constant: all red with a named test in test_frame_shift_ring_window.py.
- rows_kv_xgrow: area tolerance, vacuous-pass (areas == 0), resized refusal all red.
- Inert: removing `viol += brv` (rows_kv_xgrow.py line ~648) leaves 49 passed; so does removing `if viol: raise SystemExit("KV_PCGROW SELF-GATE FAIL")`. The tests call band_reach_gate() directly and never main()'s wiring. The gate returns a violation list that nothing proves is consumed.
- Note: main() writes `pout` before raising on a failed self-gate, so a refused row still leaves an output file (a new path, not an in-place edit).
- The real KV plan of record (plan_row_KV-AREA-C5) was not available to me: the "1,471 bands at 1.0x" and "213 bad bands" numbers are unverified by me.

### #92 (a457faa22f05)
- 14 tests pass. Reproduced a tier bug: a record carrying any CLAIM key plus a split gives the line `WARN ADV-BAND-SEAT-ANCHOR anchor on-a-record-that-claims-repair ... the two copies of this band record different boxes`, and the summary reports `2 not anchored ..., 0 whose two copies disagree`. Cause: findings() tests `name.endswith("-SPLIT")` / `"-COPY"` but _claim_tag appends `-CLAIMED`, so the suffix test fails. The "CLAIMED is the strongest line" feature therefore miscounts precisely the copy/split findings; #116's acceptance table (anchor/copy/split deltas) reads from these tiers.
- Also: a passing plan prints nothing, so the size examined is reported only when something is found (a zero with no size).
- Every tolerance, the examined==0 failure, by-name second-copy lookup, orient swap and claim marker: red when broken.

### #93 (ebbfd324c1ce)
- The PR's own 14-file set: 119 passed here (baseline). drop_dead (input, n=) and fit_phy (prior, input, always-write-when-changed) mutations red. qc_s1_reach: stamp has no test and passes no argv; PR states this gap itself.
- Cannot merge before #88 (base is #88's branch).

### #109 (f439616bcfc8)
- 37 tests pass. XY/TAP/PORT refusals, ALREADY-AGREES, group refusal, all-refused-writes-nothing, no-selection, audit-of-nothing, regex selector, empty-input: red.
- Reproduced in-place overwrite: `apply P --no-tree --out P` rc 0 and P's sha256 changed. No same-path guard; the receipt keeps plan_in_sha256, but the original bytes are gone.
- `if stray:` (derivation-artifact backstop) can be removed with 37 passed.

### #111 (905f259e626f)
- 20 tests pass (needs tclsh, present). Cap, WINDOW_FULL line, hold_mm matcher, `if full:` branch of the shell patch: red.
- UNVERIFIED RISK (not run: needs OpenROAD): the escalation exists only as a retry after `check_placement` fails. If a capped first `detailed_placement` call errors outright (cells that cannot be legalized) instead of leaving placement illegal, the kit dies rather than escalates. The PR's tests use a tclsh stub in which check_placement fails; they do not exercise OpenROAD's real behaviour. Ask the author for one real log of a capped kit forced past the window.
- Running hosts: only kits generated after promotion are affected.

### #112 (2bde67457dd9)
- 24 tests in the four dly_latch_sites suites pass; each of latch==launch tap, real-tap launch/capture, pinned-literal hard check, advisory count, tap-name regexp: red.
- Real coverage loss (re-keyed wrong instance no longer caught) is stated in the PR body and I agree it is accurate. Mock odb only.

### #113 (744c309bd779)
- Tests pin current (arguably wrong) scope: existing_cut_obs whole-file, non_pg_pin_rects first-macro. Macro-scoping existing_cut_obs makes two of the four go red, which is the intended handoff. The PR says no end-to-end suppression was shown; #85's cut_lint reproduction is one.

### #114 (c11c2475fed6)
- Tautological pin by design, but real: MIN_VERIFIABLE 1->0 and 1->2 each fail it by name. 28 tests pass here (PR body says 36 passed, 10 skipped; counts differ because my extraction omits other suites; unverified why).

### #116 (0f4744c91278)
- 54 new+margin tests pass; 403 passed over 40 related files, 11 failed + 1 collection error, all from my extraction missing data files/modules (testdata json.gz, rtl, precheck, head_source_delta): unverified, not attributable to the PR.
- Reproduced a wedge in the PR's own output: after anchor_hard_bands on a plan with a collector_local_sources copy, `col_occupancy.check_keys(repaired type)` raises UnmodelledKey for `clock/landing_contract/collector_local_sources[]/band/band_anchored_from_um`. The input plan passes. The PR registers `bands/*/band_anchored_from_um` only, but the writer also puts that key in the second copy (418 of 418 hardened bands have one). This is the same class as the "pre-existing blocker" the PR says it fixes, re-created one level down. Fix: register the collector_local_sources[]/band/ path (and add a test running check_keys over the writer's output).
- CLI `anchor-bands PLAN --out PLAN` overwrote the input (rc 0, sha changed). Also the output file is written before the exit-1-on-refusal, so a partially repaired candidate exists after a refused run.
- Refusal paths (non-unique child, unreadable, multi-rect primary and secondary, uncorroborated, same-file sources, no readable pin, zero bands in scope) all red. Inert: zero-area band refusal `min(row["band_wh_um"])<=0`.
- witness-validity rules (floorplan check of counted DEF DIEAREA) are lane tooling not in this PR; not reviewed here.
- The 26-repaired / 43-refused census is from the PR body; unverified by me (no plan of record).
