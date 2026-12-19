# PR #347 review, round 3: M11 admission, provisional exception row (P9, R84)

- PR: https://github.com/bojieli/OpenTallas/pull/347 (`stack-tools-2/p9-m11-admission` -> `main`), three commits
- Head reviewed: `5b7e17e4057d420032dbb3fb26d43b9a03e4f8bc` (round 2 was `1a317c9d1781`, round 1 `e0c54af69a74`)
- Merge base `16237c80a4d1`
- Read-only: nothing merged, no hub write, no PR comment. Hub ledger read over ssh: now 151 lines (sha256 `4cbae8f6...`); its first 150 lines are byte-identical to the round-2 copy, the new line is a fifth unbound arm row (`kv3_pv_v2e`).
- Method: path-limited `git archive` (tools + `physical/common_flow`, so the `grt_layer_gate` suite runs); the PR's suites plus `test_grt_layer_gate_1217.py` (282 passed); 14 reviewer probes on the live ledger and OWNER-RULES copies; 25 source mutations.

## Verdict: APPROVE

The round-2 blocker (bind forged through free text) is closed at both the writer and the readers, and every other round-2 item I asked for is fixed and reproduced. What remains is follow-up grade and listed below. Not merged by me.

## 1. Round-2 blocker: bind injection, closed

Probe `test_FIXED_bind_injection_all_inputs`, 10 `--coord-ref` payloads on the provisional path:

- Any text containing `[bind` is refused (rc 2): the round-2 payload, the payload with trailing text, a bare `[bind`, `[bind]`, and `[bind<TAB>kit=...` (the check runs before tabs are cleaned).
- Variants that do not contain the literal (`[BIND`, `[<TAB>bind`, `[bi<CR>nd`, no opening bracket, `[ bind`) are written, but the parsed bind is the writer's own (the checked kit, 48 h). The other kit stays HELD at the hold and refused at postgen at +400 days in all 10 cases.
- `--owner` / `--die` carrying a bind land in other columns; the reader never looks there. All rows stay 7 columns.
- `strike --why` with a bind: rc 2. Full-row `--coord-ref` with a bind: rc 2, no postgen grant for the other kit.
- Reader, on hand-made rows: two binds, a bind that is not the last token, and a bind without `sha` all grant nothing; one last bind (control) grants.

Mutations W01, W02, W03, W08, R01, R02, R03 are all red.

## 2. Other round-2 items

| Item | Status | Evidence |
|---|---|---|
| +47 h / +49 h expiry | holds | postgen grants at +47 h, not at +49 h; +400 days: hold HELD, postgen refuses (R09 red) |
| copy of a struck kit | fixed | provisional for a copy with the same macro sha256: rc 2, HELD |
| confirm by another kit | fixed for another placement | full add under the struck token from a kit with another placement: `REFUSED (CONFIRM)`, struck kit stays HELD |
| arm-dir match | fixed | arm dir with one kit under `gen/` admitted, with two kits HELD; unlistable `gen/` admits nothing (R04, R05 red) |
| postgen, unreadable placement | fixed | G01 red |
| `host=` | dropped from the bind | |
| docstring, `--unit` help | fixed | |
| retry after failed generation | fixed | marker survives a failed generation + retry; a marker the lane removes is still not resurrected (K01, K02, K03 red) |
| `kit` token, type-name token, strike/re-add, wave marker | still fixed | round-1/2 probes rerun, same results |
| ledger | append-only | the 151 live lines are byte-identical after provisional + strike + full add; 3 `.bak-m11exc-*` files, each equal to the bytes before its write; live file grants exactly the 5 existing arm units (hold only) |
| count path | unchanged | old-stack mark kept for no row / provisional / struck / confirmed arm; only a `counted` row lifts it; 126 counted exceptions unchanged |

## 3. H12 (`grt_layer_gate`) judged with its suite

With `physical/common_flow` in the tree, `test_grt_layer_gate_1217.py` runs. `admits()` replaced by always-true (R07) and by never-true (R08) both go red in `test_a_recorded_low_stack_reason_an_m10_exception_unit_and_no_log_pass`. Covered.

## 4. Mutation: 25 applied, 21 red, 4 survived, none a real gap

| id | broken | reading |
|---|---|---|
| W06 | sha-reuse check looks at provisional rows only | equivalent: the ledger is append-only, so a struck row always has its provisional row, same sha, before it |
| W09 | other-token check dropped | equivalent now: the same kit has the same sha, so the sha-reuse check refuses first |
| R06 | any directory above the kit instead of the arm dir | weak: the `gen/` listing check still applies, and a lane dir has no `config.mk` / `gen/*/config.mk` to judge |
| G02 | exception while reading the placement grants | fail-closed branch, still untested (low) |

## 5. Residuals (follow-ups, none blocking)

- MEDIUM, placement edit dodges the strike. Probe `test_RESIDUAL_one_byte_placement_edit_reopens`: append a comment line to `macro_place.tcl` in a copy of the struck kit and in the M9 pair; the sha changes, a new provisional row is written (rc 0) and the hold admits for another 48 h. The M9 GRT log was not re-run for that file. The full path already refuses an M11 placement newer than its GRT log; the same check for the M9 placement against the cited M9 log would close this. It needs a deliberate edit of evidence files, so I rate it follow-up, not blocker.
- MEDIUM, full rows still grant the hold by name. A full `add` from another kit with the same token and the same placement sha confirms the unit, and the struck kit is then admitted at the hold by path component (postgen still refuses it). This is the pre-PR behaviour of full rows; binding the hold to the full row's bind would end it, but the 5 live unbound rows need a migration first.
- LOW, arm-dir launch from the hub. `bound_match` lists `gen/` locally; when ot-run on the hub judges a kit that lives on a build host, a launch by the arm dir is held (fails closed). Lanes must launch by the kit dir.
- LOW, a kept marker of a unit whose generation failed stays in `.layer_probe_keep` until that unit is generated again; the lane cannot withdraw it in between except by deleting the keep file.
- LOW, the PR body is stale: it still describes round 2 (`host=` in the bind, "35 mutations") and does not mention the round-3 changes.
- Agreed follow-ups from round 2 stand: the count-path mark for records routed under an unconfirmed / struck / expired row, pinning postgen's exceptions file to the hub copy, and `gen_phys.py` still needing the plan `stack_exception`.

## Reproduce

Kept in `/tmp/r347/scripts/`: `test_probes_r3.py`, `mutate_r3.py`, `mutation-run-r3.log` (plus the round-1/2 files). The head tree and ledger copies are deleted; re-extract `tools/die_plan tools/fleet tools/autopilot physical/common_flow` of the head into `/tmp/r347/head` and copy the hub's `M10-M11-EXCEPTIONS.tsv` and `OWNER-RULES-1206.md` into `/tmp/r347/ledger/`.
