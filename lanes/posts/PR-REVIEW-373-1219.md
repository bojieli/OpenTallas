# PR #373 review: labelled M9-receipt fallback for kits refreshed after their M9 failure

- PR: https://github.com/bojieli/OpenTallas/pull/373 (follow-up to merged #368)
- Head reviewed: `554a5d0ca6339e06325938fc6467efb96fdcef4c`; merge base with main `4e69dccd4c6a`
- Read-only: nothing merged, no hub write, no PR comment.
- Method: path-limited `git archive`; the PR's suite plus the exception suites (222 passed, run from `tools/die_plan`); 4 reviewer probes; 18 source mutations, all run by me on this head.

## Verdict: REQUEST-CHANGES (one small fix)

The intended case works and the kit-log path is no wider than before in any way that matters. But for a cancel-row cite the wrapper is compared with the wrong time, and there the new rule lets a deleted receipt through with no further step and a label that is not true (finding 1).

## What works

- Honest kit, wrapper refreshed after its M9 failure: accepted, row label `m9 receipt none (wrapper refreshed after log; mtime rule)`. The label is on the `DRY-RUN` line, so the dry diff shows it before any write.
- New-wrapper kit with the receipt deleted and the wrapper left alone (older than the cited log): refused, with the "full M9 re-run from floorplan" message.
- Equal mtimes: refused. Unreadable wrapper mtime: refused. The macro mtime rule still applies on the fallback.
- The flow refresher gives a replaced `grt183_make.sh` a fresh mtime (copy + rename; it only resets times for sign-off bundle additions and the config wrap), so the honest case really does see a wrapper newer than the log.

## Findings

### 1. BLOCKER: with a cancel-row cite the wrapper is compared with `config.mk`, not with the M9 run

`ev_t` is the cited log's mtime only when the cite is a file of the M9 kit. For a `CANCEL-DESIGN-FAIL.tsv` cite it is the M9 `config.mk` mtime. A kit's wrapper is written after its `config.mk` in the normal flow (generation writes the config, the flow refresh then replaces the wrapper), so "wrapper newer than the evidence" is true for almost every kit on that path.

Probe `test_cancel_cite_makes_the_wrapper_test_compare_with_config_mk`: a new-wrapper kit with config.mk < wrapper < M9 log, the receipt deleted, the wrapper not touched, cited by its cancel row: rc 0, and the row says `wrapper refreshed after log`, which is false for that kit. The control (same kit state, the kit's own log cited) is refused, rc 2.

After #368 this case was always refused (stamped wrapper, no receipt). So on the cancel-cite path #373 is wider than the prior state: `rm grt_run_receipt.json` alone reopens the mtime rule, no stamp edit and no touch.

Fix asked for: for a cite that is not a file of the kit, compare the wrapper mtime with the time of the cited cancel row (its first column, which `check_m9_fail` already reads), or refuse the labelled fallback on that path. Add the probe above as a test.

### 2. Kit-log cite: the same-uid residual, before and after (COORD questions 1 and 2)

Probe `test_attack_paths_before_and_after`, on a new-wrapper kit that wrote a receipt, with the placement edited in both kits and the mtimes put back:

| Steps after the edit | Result | Row label |
|---|---|---|
| nothing | rc 2 | |
| `rm` receipt | rc 2 | |
| `rm` receipt, wrapper older than the log | rc 2 | |
| A (already possible after #368): `rm` receipt + edit the stamp comment in the kit's wrapper | rc 0 | `kit wrapper predates it; mtime rule` |
| B (new): `rm` receipt + `touch` the wrapper | rc 0 | `wrapper refreshed after log; mtime rule` |

- Cost: the same, two commands either way. `touch` replaces `sed`.
- Exposure to audit: both rows carry a fallback label in the dry diff. The wrapper mtime is that of the kit's own copy, which the lane controls.
- One real difference: in path A the kit's wrapper no longer matches rt byte for byte, so a content check (the STALE-KIT-TOOL md5 advisory) can see it. In path B the wrapper stays byte-identical to rt; only its mtime moved. So B is slightly harder to catch by content, and the label is the only signal.
- For the audit of a `wrapper refreshed after log` row: the kit's `flow_refresh.jsonl` should show a refresh of `grt183_make.sh` after the cited log's time. A row with that label and no such entry is suspect. The writer could check this itself (another lane-owned file, but one more thing to forge).

I rate this as the stated residual, not wider in cost.

### 3. LOW

- The PR text says "7 new tests, 9 mutations"; COORD's note says 8 and 8. The suite at this head has 39 tests in the file and all pass.
- A receipt that exists is still always used, whatever the wrapper mtime (mutation F18 red), so the new rule cannot override a real receipt.

## Mutation: 18 applied, 17 red, 1 survived (equivalent)

Survivor F06 (unreadable evidence mtime allowed at the wrapper test): the macro mtime rule right after it refuses the same condition, so the outcome does not change.

Red: never refused, always refused, equal counts as newer, comparison reversed, unreadable wrapper mtime, label not set, label text, old-wrapper label, macro rule skipped, stamp test dropped, stamp test never true, message text, waiver path, full-row label, provisional-row label, kit-log evidence time replaced by config.mk, existing receipt ignored.

No test covers the cancel-cite path of the new rule, which is why finding 1 is not caught.

## Reproduce

`/tmp/r347/scripts/test_probes_373.py` (run from `tools/die_plan` of the head tree), `spec_373.py` with `mutate_cwd.py`, `mutation-run-373.log`. Tree copy deleted.
