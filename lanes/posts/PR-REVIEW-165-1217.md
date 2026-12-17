# PR-REVIEW-165-1217 -- independent review of PR #165 (REVIEW-165, Sonnet)

Head verified with gh/fetch: 2470f87bd4e6d8af84feb8269faed656a0702b7d. VERDICT: **APPROVE** (the gate numbers reproduce exactly; three non-blocking findings below, none changes the verdict).

## What I ran
1. Diff vs parent (4 files, all tools/die_plan: kvpc_exact_m45.py, kvpc_exact_m45_gate.py, test_kvpc_exact_m45.py, test_kvpc_exact_m45_gate.py). Nothing else touched. The generator writes only `--out` (+ `<out>.exact.tmp`, unlinked) and the receipt; the gate works in a tempdir under `--work` and writes a LEF only with explicit `--after-out`. In my runs nothing was written to any kit view dir (outputs only /srv/opentallas-scratch2/claude/REVIEW-165/ on intel3).
2. Gate on intel3 (head archived to my dir, author's inputs read-only, exact command from the PR body):
   - pcc PASS before 5dda73a74b7f03cc after 28c79df3c979840c; M4 HALO-EMPTY 21 / HALO-OWN 1923 / SLIVER-RESIDUE 22; M5 HALO-EMPTY 18 / HALO-OWN 2030; ADDED 0; check_rc 0/0; rc=0. Identical to the PR; `--expect-before-sha` of pub1125c matched.
   - pcf PASS before cfdba87cc9bd4276 after 68d89edcb32dc0a3; M4 HALO-OWN 298; M5 HALO-EMPTY 3 / HALO-OWN 332; rc=0. Identical.
3. Negative control (own_wire forced True = #162 contact rule, same inputs): pcc FAIL M5 FOREIGN 9, HALO-EMPTY 20, NO-PIN-UNEXPLAINED 4, PG-CUT 1 (after 64f6223e...), pcf FAIL M5 FOREIGN 4, PG-CUT 2, HALO-EMPTY 5; rc=1 both. Matches the PR exactly.
4. Gate exit codes, by injecting into a COPY of the generator (only on the own_cut=True path, so before stays the reference): extra cut of a real foreign M4 wire + the VDD M5 strap -> `FAIL ... M4 FOREIGN 1, M5 PG-CUT 1`, rc=1. Wrong `--expect-before-sha` -> FAIL rc=1. Output altered outside M4/M5 (CLASS BLOCK -> CORE) -> check_rc 1/1, FAIL rc=1. (First attempt injected into both before and after, which the gate cannot see by design: it judges before-minus-after only; a defect already in the reference is caught only by `--expect-before-sha`. Not a bug, but it must always be passed.) NO-PIN-UNEXPLAINED and ADDED fail paths are covered by the gate's unit tests (mutants killed, below), not run on real data.
5. Tests: from a path-limited git archive (tools/die_plan + physical/common_flow + tools/autopilot, ~216 MB, deleted) in python3.12: **21 passed** (17 + 4), not 33 as the PR says. The 33 probably counts something else; the PR text should say 21 or name the other 12.

## Mutation check (23 mutants of my own, pyc disabled; 20 killed, 3 survived)
Killed (20 of 23, listed): touch->strict overlap; vertical same-width->inside-extent; contact-is-own; all-pin zones; first-pin-only; no own cut; grow check off; grow check weakened to < 1 x min width; keep own core; cut by pin not zone; own set empty; horiz/vert swap; gate: PG not failing, FOREIGN not failing, unexplained->owned, ADDED ignored, sliver tolerance huge, grown_hit ignored, verdict always PASS, `pg` branch reorder.
Survived:
- S1 horizontal-pin same-width -> inside-extent (`(r[1],r[3])==(p[1],p[3])` replaced). No test has a horizontal pin with a wider foreign rect over it; the false-port test kills only the vertical form. On the real data, with BOTH forms mutated the gate still PASSES (after cb9e022d..., 2 more M5 HALO-EMPTY regions, no metal under them), so the gate cannot tell that rule from the real one on these views; only a unit test can, and the horizontal one is missing.
- S2 `if rb != 0 or ra != 0` (check_rc) removed and S3 `expect_before_sha` ignored: the gate's `check()` has NO unit test at all (only `judge` is tested), so these two exit-code guards are untested. I verified both on real data by hand (item 4), but nothing in the suite would catch a regression.

## Rule analysis (own_wire)
- own_wire has no net identity; the LEF OBS carries no nets. It is geometry only: meets the pin (shared edge counts) and equal narrow-axis extent. Demonstrated: a collinear same-width rect abutting the pin end-on (gap 0) is own (True); a 24 nm gap, or a 48 nm wire centred on a 24 nm pin, is not.
- Can a foreign same-width wire sit end-on to a pin in a DRC-clean core? For REAL metal no: touching metal is the same conductor, so contact implies same net, and a different net needs >= min space (24 nm) gap and then does not touch. The only exposure is abstract stubs / false ports (not metal) that end exactly on a foreign wire of the same track and same width; stubs observed are 54 nm wide and false ports 816 nm wide, so equal-width collinear is not hit on pcc/pcf, and the gate classes any such cut as FOREIGN against the ODB dump (it passed). Net check at generation time would need the ODB; the gate is the substitute and must be run per view.
- Pin A's own wire passing within grow of pin B: stays covered (test_v4_own_wire_of_pin_a_is_foreign_at_pin_b; mutant all-pin-zones killed). One conductor meeting two pins: cut by both zones only (mutants first-pin-only killed). PG straps: not own to signal pins (their width differs, 120 nm) and their cut is a gate FAIL (verified by injection). Macro-edge pins: grow clamped to bbox; real edge pins (es187, po273) are in the tests.
- Gate looseness (low): FOREIGN means "metal net not in the set of nets of pins within 50 nm of the region". At 48 nm pitch a region can border two pins, so cut metal of the neighbour pin's net would be classed HALO-OWN. By construction the cut only removes the own wire's grown shape, never another rect's OBS, so I could not produce this on real data; just state it.

## Findings (non-blocking)
1. Test count 33 in the PR vs 21 actually collected.
2. Missing tests: horizontal inside-extent mutant (S1) and any test of `check()` exit/`--expect-before-sha`/check_rc (S2, S3). Suggest a tmp_path integration test of `check()` with a 2-pin synthetic view returning 0, and 1 for a wrong sha.
3. Gate depends on `--expect-before-sha` for any defect in the reference; make it required (or WARN loudly) for kit use.

## Not verified
- The shapes TSVs (pcc_m45_shapes.tsv, pcf_m45_shapes.tsv) were not regenerated from the signed ODBs (needs the ORFS docker image); I trusted the author's dumps, and only checked they have plausible content (pcc: 2033 BPIN M4, 2067 + 132 PG BPIN M5, 92028/37385 WIRE, 132 VDD/VSS SWIRE M5).
- No router run or DRC on a LEF regenerated by this head (the PR says COORD does a one-kit trial; I did not).
- Whether the 3 Short M4 / 33 markers of pc_v1 disappear with after-LEF 28c79df3 is not tested.

Cleanup: local /home/ubuntu/.claude/jobs/7fb75b18/tmp/review-165 deleted. On intel3 /srv/opentallas-scratch2/claude/REVIEW-165/ keeps small scripts, variant copies (v_*), pcc.json, pcf.json (a few MB); ot-delete is not on intel3's PATH and raw rm of /srv is blocked, so COORD can ot-delete it.

---
# ROUND 2 -- delta 2470f87b..2a112690ca1780d84dcf8a5e52967a6721b0c601 (full sha verified via fetch; PR head)

VERDICT: **APPROVE**. One minor untested guard remains (below). Delta: gate per-piece proximity, EXPOSED class, '# dbu' header, mandatory --expect-before-sha / --reference-only; kvpc_exact_m45.py itself not changed in the diff (only the gate, its tests, and kvpc tests).

Work dir on intel3: **/srv/opentallas-scratch2/claude/REVIEW-165b/** (small: archive tools/die_plan, variant copies v_*, w/, inj.json, scripts; nothing created in REVIEW-165). Local scratch deleted.

Run myself on intel3 from the archived head (same author inputs, read-only):
- pcc PASS before 5dda73a74b7f03cc after 28c79df3c979840c, counts identical to the PR (M4 21/1923/22, M5 18/2030), rc 0. pcf PASS cfdba87cc9bd4276 -> 68d89edcb32dc0a3, counts identical, rc 0.
- Negative control (own_wire forced True): pcc FAIL M5 EXPOSED 4, FOREIGN 9, PG-CUT 1, rc 1 (after 64f6223e...); pcf FAIL FOREIGN 4, PG-CUT 2, rc 1. Matches COORD's stated numbers (the old NO-PIN-UNEXPLAINED 4 are now EXPOSED 4 by the per-piece rule).
- Without --expect-before-sha: `KVPC_GATE NOT-RUN ValueError: --expect-before-sha is required ...`, exit 2 (a refusal, not a pass). With --reference-only: runs, PASS, rc 0.
- Injected defects into a generator copy (after-path only): foreign M4 wire cut -> FOREIGN 1 rc 1; VDD M5 strap cut -> PG-CUT 1 rc 1. A 8-16 nm strip beside a foreign wire whose metal is still covered -> NO-PIN-UNEXPLAINED 1 rc 1 (still fails; EXPOSED does not fire because EXPOSED requires the metal itself to be UNCOVERED by the after OBS, which is the #162 situation seen in the negative control).
- My own judge fixtures: (a) L-shaped removed region, pin b inside bbox+50 but >48 nm from either piece, b's net metal in one piece -> FOREIGN (old per-region rule would have excused it as HALO-OWN); same with pin within grow -> not FOREIGN. (b) foreign metal 10 nm beside a removed piece, uncovered -> EXPOSED, rc FAIL. (c) PG inside + foreign exposed -> PG-CUT first; foreign inside + other foreign exposed -> FOREIGN first: old classes keep priority. (d) dump with `# dbu 2000` is scaled by 2000 (metal at 10000 dbu = 5 um -> FOREIGN); the same rows without header use 1000 (different result): the header wins over the flag. Old dumps without header still work (default 1000), so the existing pcc/pcf TSVs run.
- Tests: **26 passed** (two kvpc files; PR corrected 33 -> 26). Round-1 findings S1 (horizontal inside-extent) and S3 (expect-sha) are now KILLED.
- Mutants (20, pyc disabled): 19 killed, 1 survived. Killed: horiz and vert same-width->inside, contact-is-own, no own cut, grow check off, per-piece proximity widened, EXPOSED not failing, exposed spacing 0, exposed ignoring after-coverage, exposed counting near nets, dbu flag beating header, dbu default wrong, mandatory sha off, --reference-only ignored, sha mismatch ignored, severity order reversed, PG-CUT branch removed, FOREIGN branch removed, ADDED ignored.
- SURVIVED: `if rb != 0 or ra != 0` (check_rc) removed: 26 still pass, i.e. the "generator check failed -> gate FAIL" guard is still not unit-tested (the end-to-end test covers sha only). I verified that guard by hand in round 1 (output with CLASS changed -> check_rc 1/1, FAIL rc 1); the line is unchanged. Minor, non-blocking; suggest a one-line test with a corrupted base.

Not verified: shapes TSVs still not regenerated from the signed ODBs; the new dump header line was not produced by a real openroad dump run (only the reader was tested with fixtures); no router/DRC trial.
