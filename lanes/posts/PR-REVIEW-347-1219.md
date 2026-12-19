# PR #347 review: M11 admission, provisional exception row (P9, R84)

- PR: https://github.com/bojieli/OpenTallas/pull/347 (`stack-tools-2/p9-m11-admission` -> `main`), one commit
- Head reviewed: `e0c54af69a7485c75436e418a226ec93eca69464`
- Merge base: `16237c80a4d1c1303d52f723bbccdd61527c6580`; main tip at review `66dd8441a38edcb93dfa4045f8a79815f40f1981` (none of the touched files changed on main since the base)
- Reviewer: independent, read-only. Nothing merged, nothing written to the hub, no PR comment posted.
- Method: path-limited `git archive` of the head into `/tmp/r347/head`; the PR's 5 suites run (222 passed); 13 reviewer probes against a copy of the live hub ledger (150 lines, sha256 `294d9a6b...`, read over ssh from intel2) and the live `OWNER-RULES-1206.md`; 51 source mutations.

## Verdict: REQUEST-CHANGES

The reader/writer mechanics are sound and compatible with the live ledger, and the count path does not treat a provisional row as a granted exception. But as a safety gate the provisional row has two holes that let an M11 route pass with no real exception (findings 1 and 2), and three more that weaken it (3, 4, 5). Each was reproduced with a probe on the head code, not inferred.

## Findings, ranked

### 1. BLOCKER: the default unit token is the arm directory, and on the live layout that directory is named `kit`

`--unit` is optional for `add` (`m11_exception.py:933`, `default=""`), and `build_row` takes `tokens[0]`, which is `parts[-3]`, the directory above `gen/` (`m11_exception.py:726-732, 763`). The help text says "default: the kit dir name", which is wrong.

The live ledger row `ot_s81sl_leaf__t29` shows the real fleet layout: `.../S81-LEAF-OVF/t29p/m11_armC/io/ot_s81sl_leaf__t29/kit/gen/ot_s81sl_leaf__t29`. The arm directory is literally `kit`, and `kit` is not in `GENERIC_UNITS` (`ot_m12_hold.grantable("kit")` is True).

Probe `test_HOLE_default_token_is_the_arm_dir_named_kit`: `add --provisional "OWNER 12-18"` with no `--unit` on that layout returns 0 and writes unit `kit`. After that, a different lane's `.../ANOTHER-LANE/t5/kit/gen/some_other_type` M11 kit is admitted by the hold (`refusal == ""`) and by postgen (`exception_grant` returns the row).

The same default existed for full rows before this PR, but there the M11 kit's own GRT had to exist. The provisional path removes that, so one command from an M9 failure opens M11 for every `*/kit/gen/*` kit on the fleet.

Asked for: make `--unit` required (at least with `--provisional`), refuse `kit` and similar layout names in `grantable`, fix the help text, and add a test on the real `kit/gen/<type>` layout.

### 2. BLOCKER: an unconfirmed provisional row grants forever

The row carries no creation time and no expiry (7 columns; reason text has the owner ref, sha256 and M9 cite only), and no reader checks age or confirmation. Probe `test_HOLE_no_expiry_and_no_timestamp`: with the clock moved 400 days forward, the hold still admits and postgen still grants. Nothing forces the confirming `add`; a lane that never runs it keeps M11 indefinitely. A lane whose M11 GRT came out badly has no reason to confirm or strike.

Because the row has no timestamp, a time limit cannot be added in the readers alone; the writer has to record it.

Asked for: the writer records an expiry (UTC) in the row, `exception_rows()` drops an expired provisional row, and a test proves it by moving the clock. Alternatively the hold stops honouring a provisional row once the kit has a GRT log of its own.

### 3. HIGH: the row is bound to a name only, so it is reusable for other kits

The grant is "any path component equals the unit" at both gates. Nothing binds the row to the kit path, host, or macro placement that the writer checked.

- Probe `test_HOLE_unit_not_required_and_token_reuse`: a kit in another lane directory with a different macro placement and density, same arm dir name, is admitted by hold and postgen.
- Probe `test_HOLE_unit_kit_dir_name_admits_every_arm_of_the_type`: with `--unit <type name>` (the form all 4 live arm rows use), one provisional row admits an unrelated arm of that type anywhere.

Side effect to be aware of: postgen now reads the same rows, so the 4 existing confirmed rows (`dsdv_slice_lepw_mus_C__t1`, `ot_s81sl_leaf__t29`, `dsdv_slice_c1x_C__t1`, `dsdv_slice_c1x_C__t9`) start granting `stack_exception` to any kit of those type names the moment this merges. That is the design, but it is a new grant for existing rows and is not stated in the PR.

Asked for: for provisional rows at least, record the kit path + host + macro sha256 as fields the readers compare, or restrict provisional rows to the arm-dir token and require it to be unique.

### 4. HIGH: `strike` is not durable

Probe `test_strike_is_not_durable_other_token`: after `strike --unit <arm dir>`, a second `add --provisional` with the same token is refused (DUP), but `add --provisional --unit <kit dir name>` returns 0 and the hold admits the struck kit again. The M9 evidence that justified the first row still exists, so re-adding costs nothing.

The opposite also holds: a struck token can never be confirmed (a full `add` returns DUP), so a wrongly struck unit needs a hand edit of the ledger.

Asked for: a provisional `add` refuses when a struck row exists for either token of the kit; decide and document how a struck unit is legitimately reopened.

### 5. HIGH: the wave-dir marker and the keep directory widen and harden the LAYER_PROBE bypass

LAYER_PROBE is the gate that needs no row. In `judge()` the probe test comes before the M12 check, so a marked stack13 kit is admitted at M10, M11, M12 and M13.

- Over-grant. Probe `test_HOLE_wave_marker_admits_m12_and_every_unit`: one `W/LAYER_PROBE`, no exception row; after `probe_restore_cmd` every unit of the wave is admitted at M11, M12 and M13. The copy is `cp -p`, byte-identical, so a unit marker made by the wave cannot be told from one a lane wrote for a specific measurement. Before this PR a lane had to mark each kit; now one file marks every current and future unit of the wave on every regeneration.
- No revocation. Probe `test_HOLE_removed_probe_comes_back_from_the_keep_dir`: `.layer_probe_keep/<unit>` is never cleared. Delete a unit's marker by hand, regenerate, and the wave restores it.
- Direction. The PR says three gates collapse into one row, yet it makes the rowless gate permanent across regeneration.

Asked for: drop the wave-level marker, or restore a marker only for a unit that has an arm row; remove the kept copy when the unit has no marker at keep time; write provenance into a restored marker.

### 6. MEDIUM: count path is correct for the row, but nothing requires confirmation before a record counts

Checked: `tally_marks.m10_m11_exceptions` is the only count-side reader (via `old_stack`, used by `stage1_tally`; `routed_tier` and the export tools do not read the file). It excepts only rows whose `counted` starts with `counted`. On the live ledger copy, a provisional row and a struck row except nothing, add no "refused row" noise, and leave the set of counted exceptions unchanged (126 counted M10 rows in the live file). So a provisional row never clears the old-stack mark.

Gap: there is no mark for "routed under an unconfirmed or struck provisional row". Such an M11 record counts exactly like one from a confirmed arm (with the old-stack mark if `layers_measured` listed it in OLD-STACK.tsv, unmarked if not). If the owner rule is that an M11 record must not count or export until the row is confirmed, that check does not exist yet.

### 7. MEDIUM: postgen trusts whatever file it is given, and the receipt does not say which

- Default path is `~/coord/lanes/M10-M11-EXCEPTIONS.tsv` on the host postgen runs on. A build host without `~/coord` gets no grant (fails closed, feature inert off-hub); a build host where a lane creates that file gets a grant from a file that is not the hub ledger.
- Probe `test_postgen_grant_from_any_file`: `--exceptions` accepts any file; a one-line hand file with `counted = arm` grants.
- The receipt's `exception_row` records unit, layer, counted, but not the file path, its sha256 or the row.

The hold on the hub is still a second gate here, so this is not a full bypass alone.

### 8. MEDIUM: the stated goal is not reached on the main path

`gen_phys.py:11166` still calls `stack13.resolve(P.layer_budget, os.environ)`, which refuses `OT_GEN_STACK13_MAX=M11` without the plan's `stack_exception`, before postgen runs. The PR's Limits section admits this. The new postgen test stubs generation, so it does not show the wave getting an M11 kit from a row alone. Lanes will still need the plan exception, i.e. two gates, not one.

### 9. MEDIUM: writer

- flock (directory) and content match (RACE re-read) are present in both `append_row` and `strike_row`; atomic temp + rename; mode kept.
- No `.bak` is written. This matters more now: confirm and strike rewrite a row in place in a file whose contract was append-only. `append_row`'s docstring ("the bytes of the existing file are kept as its prefix") is no longer true.
- Probe `test_confirm_erases_the_provisional_record_and_makes_no_backup`: after confirm the ledger has no trace that a provisional grant existed (ref, who, M9 cite text of the provisional row are gone).
- Dry-run is opt-in (`--dry-run`), not the default; a bare `add --provisional` writes.
- Format: 7 columns, header check passes on the live file; add and strike left all 150 existing lines byte-identical (probe `test_real_ledger_compat_...`). The live 12-18 OWNER entry passes `check_owner_ref`.

### 10. LOW

- The provisional path needs no `M11-WAIVER-AUTH.tsv` row and the owner ref is a date only, valid for any unit and any year. This matches the hub's 12-18 entry ("M11 is allowed now for units over the M9 gate ... cite = this owner instruction + the M9 GRT overflow"), but together with findings 1-3 the M9 fail cite is the only per-unit evidence.
- `--provisional` with `--owner-waiver` exclusion and the "no macro placement file" refusal are untested.

## Mutation results: 51 applied, 35 RED, 16 survived

The PR body claims 12 mutations. Survivors (guard present in the code, no test fails when it is broken):

| id | guard broken | note |
|---|---|---|
| X03 | provisional: M9 pair check (same macro sha256, density, M9 layer) skipped | the pair rule the owner named; untested on the provisional path |
| X07 | provisional: any `--unit` accepted | ties to finding 1 |
| X04 | provisional + owner-waiver exclusion | |
| X05 | provisional: missing macro placement file accepted | |
| X11 | confirm: a struck row can be replaced | |
| X12 | confirm: more than one row of the unit | |
| X17 | strike: exactly-one-row check | |
| X19 | strike: RACE content-match check | append's RACE is tested, strike's is not |
| X20 | strike: flock removed | |
| X21 | strike: header check | |
| X23 | strike: file mode kept | |
| H04 | reader: unreadable file grants none | not covered by these 5 suites |
| P03 | postgen: file consulted for M12 | equivalent: `resolve` refuses M12 again |
| P07 | postgen: PRESENT receipt records the row | only PATCHED is tested |
| P08 | postgen: reader import failure grants | fail-open on import error is untested |
| P09 | postgen: `--exceptions` CLI arg wired to `ensure` | |

RED (tested): owner ref, M9 fail cite, stack13 check, struck label, confirm only a provisional row, no second provisional, in-place replace, strike only a provisional row, empty why, dry-run, reader arm/layer/grantable filters, postgen unit + layer match, plan exception not overridden, no-row refusal, PATCHED receipt, all 9 kit_wave keep/restore mutations.

## What I checked against the five questions

1. Forge / reuse / struck / expiry: `--unit` is not required; default token can be `kit` (finding 1); row reusable by name (3); a struck row grants nothing but is trivially replaced (4); no expiry and no timestamp (2).
2. Wave marker: yes, an over-grant, and it reaches M12/M13 and survives deletion (5).
3. Count: a provisional row is not treated as granted (correct); no mark or gate distinguishes an unconfirmed-row record (6).
4. Writer: flock yes, content match yes, `.bak` no, dry-run not default, format compatible with the live 149 data rows (9).
5. Mutation: 16 survivors listed above.

## Reproduce

Scratch kept: `/tmp/r347/scripts/test_probes.py`, `/tmp/r347/scripts/mutate.py`, `/tmp/r347/scripts/mutation-run.log`. The head tree copy and the ledger copy were deleted; to rerun, re-extract `tools/die_plan tools/fleet tools/autopilot physical/common_flow/stack13` of the head into `/tmp/r347/head` and copy the two hub files into `/tmp/r347/ledger/`.
