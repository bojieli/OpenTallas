# PR #368 review, round 2: M9 cite bound to the M9 run's own receipt

- PR: https://github.com/bojieli/OpenTallas/pull/368
- Head reviewed: `8570ab3e33f123dc1614bfbd9ff78605c5f8648c` (round 1 was `08e1cc00939e`); merge base with main `059dcc07c973`
- Read-only: nothing merged, no hub write, no PR comment.
- Method: path-limited `git archive`; the PR's suite plus the exception suites (215 passed, run from `tools/die_plan`); 8 reviewer probes with the real wrapper; 26 source mutations; `bash -n` on the wrapper; `test_grt183_kit.py` with the head and the base wrapper.

## Verdict: APPROVE, with one operational point COORD should decide before the rt promotion

Both round-1 blockers are closed the way COORD specified, and every guard is tested. What remains is the same-uid residual (finding 2) and a fail-closed side effect on honest kits that were already past floorplan (finding 1). The PR body is stale and still makes the round-1 claim; it should be rewritten.

## Round-1 findings: status

| Item | Status | Evidence (probe) |
|---|---|---|
| (1) delete the receipt | fixed | new-wrapper kit, touched edit: with receipt rc 2; after `rm grt_run_receipt.json` rc 2 ("has the receipt-writing grt183_make.sh but no grt_run_receipt.json") |
| (2) `grt183_make.sh true` | fixed | writes nothing; the receipt is byte-identical; add rc 2 |
| (2) first writer wins | fixed | GRT-only re-run after an edit keeps the first sha, appends one `later` entry, prints `OT_GRT_RECEIPT kept first sha256=...; placement CHANGED`; add rc 2 |
| (2) revert after a change | refused | A -> B -> A: the `later` entry stays, add rc 2 |
| (3) resume receipt | fixed | a receipt taken with a `2_*.odb` present has `floorplan_present: true` and is refused (PR test; mutations C03, V04 red) |
| (4) schema v2, every field | fixed | each of the 7 fields removed in turn: rc 2; the round-1 three-key v1 file: rc 2 |
| (4) log age from `written_utc` | fixed | receipt file mtime set to 1970, log 5 s before `written_utc`: rc 2; log 5 s after: rc 0 |
| (4) log line | present | `OT_GRT_RECEIPT written sha256=... floorplan_present=...` |
| (5) waiver path | tested | mutation C16 red |

## Findings

### 1. MEDIUM (operational, fails closed): an honest kit whose wrapper is refreshed after its M9 failure cannot be cited

The wave's flow refresh replaces a kit's `grt183_make.sh` from `rt/current` at generation and before place, also on a resume. Probe `test_operational_refreshed_wrapper_on_a_kit_that_already_ran`: an unedited M9 kit that failed before this change and then gets the new wrapper is refused ("receipt-writing wrapper but no receipt"). The message says "re-run the M9 GRT". Doing that writes a receipt with `floorplan_present: true`, which is refused too. The only way to a citable M9 failure is a full M9 re-run from before floorplan in a clean run directory.

This is the safe direction, but after the promotion it applies to every M9 kit that is resumed or refreshed, which matters for the units the owner wants on M11 quickly. Options: accept it and say so to the lanes; or allow the labelled mtime fallback when the cited log is older than the kit's wrapper copy (the run predates the wrapper). Either way the refusal message should say "re-run the M9 kit from floorplan", not "re-run the M9 GRT".

### 2. Same-uid residual, measured

A lane that owns the kit can still get a row for an edited placement. None of this is new in kind; the cost went up from one `touch` to the following:

- Fallback path: delete the receipt and change the stamp comment in the kit's own wrapper copy (one `sed`), or delete the wrapper file. Both give rc 0, and the row is labelled `m9 receipt none (kit wrapper predates it; mtime rule)`, so COORD can audit such rows; after the promotion date that note on a freshly generated kit is a flag.
- Receipt-labelled path, no hand-written JSON (probe `test_RESIDUAL_fresh_receipt_for_an_edited_placement`): delete the receipt, move the floorplan database aside, run the wrapper once with `make --version`, move the database back, touch the log. rc 0, and the row says `m9 run receipt sha256 <edited>`. Five shell steps; this one leaves no label.

The code comments and one test name the wrapper-replacement case as the stated residual. The PR body does not: it still says "what it cannot do is make a touched edit pass", which is not true for a lane that means it. Please replace the body with the round-2 description and these two paths.

### 3. LOW

- The wrapper writes when the command contains the substring `make` anywhere (the tests rely on a file named `fake_make.sh`), and the writer accepts any `cmd` containing `make`. `make --version` passes both. Recording the make targets and requiring a stage target would tighten it.
- A garbled or v1 receipt is treated by the wrapper as absent and replaced at the next make run, so "never replaced" holds for readable v2 receipts only.
- A legitimate placement change in the same kit directory is refused until the receipt is deleted and the run directory cleaned. The lanes need that procedure written down, since it is also step one of the forgery above.
- `test_grt183_kit.py`: the same 6 tests fail with the head wrapper and with the base wrapper in my partial tree (missing runner files), so the wrapper change adds none.

## Mutation: 26 applied, 26 red

Writer: stamp check, stamp constant, `floorplan_present`, `later` (ignored, junk tolerated), cmd, layer, sha, null sha, log age, log age from file mtime, v1 schema, `by`, field types, unreadable receipt, waiver path, provisional path, fallback note. Wrapper: writes for any command, replaces an existing receipt, does not record a change, `floorplan_present` always false, failure stops the stage, no log line, stamp comment removed, unchanged re-run rewrites the time.

## Reproduce

`/tmp/r347/scripts/test_probes_368_r2.py` (run from `tools/die_plan` of the head tree), `spec_368_r2.py` with `mutate_cwd.py`, `mutation-run-368-r2.log`. Tree copy deleted.
