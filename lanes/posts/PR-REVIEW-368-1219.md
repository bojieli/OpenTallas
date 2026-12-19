# PR #368 review: M9 cite bound to the M9 run's own receipt

- PR: https://github.com/bojieli/OpenTallas/pull/368
- Head reviewed: `08e1cc00939eb4fc22c837c64b4543e0137d0cd9`; merge base with main `f8856ebd8e32`
- Read-only: nothing merged, no hub write, no PR comment.
- Method: path-limited `git archive`; the PR's suite plus the exception suites (195 passed, run from `tools/die_plan`); 6 reviewer probes using the real wrapper; 14 source mutations; `test_grt183_kit.py` run with the head wrapper and with the base wrapper.

## Verdict: REQUEST-CHANGES

The receipt check itself works: with a receipt in place, a touched edit is refused where the mtime rule passed. But the PR's central claim, "what it cannot do is make a touched edit pass", is false in three ways that need no forged file, only `rm` or the project's own wrapper. Two of them (findings 1 and 2) should be closed before merge. COORD's criterion that absence of the receipt must not be exploitable is not met.

## Findings

### 1. BLOCKER: deleting the receipt reopens the mtime rule

Probe `test_DOOR_delete_the_receipt`: the M9 kit ran with the new wrapper and has a receipt. After the edit in both kits with mtimes put back, `add --provisional` is refused (rc 2). After `rm grt_run_receipt.json` the same command returns 0, and the row says `m9 receipt none (mtime rule)`.

The writer never asks whether the kit should have a receipt. It does not look at the kit's `grt183_make.sh` for the receipt stamp, at `run_grt.log`, or at any date. The PR's own test shows this and calls it "stated".

Asked for: when the receipt is absent, refuse if the M9 kit's wrapper is the new one (it carries the `M9-RECEIPT` block), or if the cited run postdates the change. The fallback then applies only to kits that really ran before the receipt existed. The wrapper should also print one `OT_GRT_RECEIPT written sha256=...` line, so `run_grt.log` shows that a receipt was written for that run. Test: new wrapper + no receipt = refused.

### 2. BLOCKER: any wrapper invocation rewrites the receipt, with no stage run

The receipt is written at the top of the wrapper for every command except `print-` targets. It hashes whatever the file is at that moment.

- Probe `test_DOOR_rerun_the_wrapper_no_stage`: after the edit, `OT_GRT183_WORK=<M9 kit> bash grt183_make.sh true` rewrites the receipt with the edited sha (`cmd: "true"`). Touch the old log, and `add --provisional` returns 0. The row then says `m9 run receipt sha256 <edited sha>`, so it reads as receipt-bound evidence. That is worse than the labelled fallback.
- Probe `test_DOOR_grt_stage_rerun_after_an_edit_without_floorplan` (the timing question): the placement is consumed at floorplan, but the receipt is taken when a later stage starts. Re-running only the GRT stage after the edit records the edited file and produces a genuinely newer log, while the routed design still has the old placement. rc 0.

So the receipt proves "this was the file when the wrapper last ran", not "this run routed this placement".

Asked for: record the sha when the placement is consumed (the floorplan / macro-place target) and do not replace it from a later stage; if a later invocation sees a different file, record that as a change (keep the first sha, add `placement_changed: true` or a history list) and have the writer refuse. The writer should also require the receipt's `cmd` to be a stage run. Tests: a `true` invocation and a GRT-only re-run after an edit must both be refused.

### 3. MEDIUM: the receipt is written by the kit-local copy, into the kit dir

`core_flow` copies `grt183_make.sh` into each kit and the runner calls `bash /work/grt183_make.sh`, so the tool that writes the receipt is a file the cite-writing lane owns, and the receipt sits beside it. Probe `test_DOOR_hand_written_receipt`: a three-key JSON (schema, sha, layer; no `by`, no time, no `cmd`) with an mtime older than the log is accepted, rc 0. The PR states this residual ("forge receipt and file together"), and it is the same-uid limit of the whole family. It should at least require all the fields the wrapper writes, and compare `written_utc` rather than the file's mtime for the log-age check.

### 4. LOW

- Waiver path: the receipt check is wired but untested (mutation R10 survives).
- With a receipt and a CANCEL-DESIGN-FAIL cite (not a file of the kit), no time relation is checked at all, only the sha.
- `test_grt183_kit.py`: the same 6 tests fail with the head wrapper and with the base wrapper in my partial tree (missing `physical/die_plan` runner files), so the wrapper change adds no failure there. The author counts 7 in a full checkout.
- `synth_lint_checkpoint.WRAPPER_DIGEST` matches neither the base nor the head wrapper; already stale before this PR.

## What works

- Unedited pair with a receipt: accepted, row carries `m9 run receipt sha256 ...`.
- Touched edit with the receipt left alone: refused.
- Receipt saying M10, null sha, wrong schema, garbled JSON, cited log older than the receipt: all refused.
- A receipt that cannot be written never stops the stage; `print-` targets leave it alone; the write is atomic.

## Mutation: 14 applied, 13 red, 1 survived (R10, waiver path)

## Reproduce

`/tmp/r347/scripts/test_probes_368.py` (run from `tools/die_plan` of the head tree), `spec_368.py` with `mutate_cwd.py`, `mutation-run-368.log`. Tree copy deleted.
