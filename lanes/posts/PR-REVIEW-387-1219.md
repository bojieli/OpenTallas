# PR #387 review: seam tools for svc type names (named piece pair, `_p_<n>` stem)

- PR: https://github.com/bojieli/OpenTallas/pull/387 (lane CLOSURE-SVC-HI), two commits
- Head reviewed: `52720a97589d6f5e86430a490cdb03fe903ae1b2`; merge base with main `a8a46c3531e0`
- Read-only: nothing merged, no PR comment, nothing written on the hub host. Two real plans and the lane's evidence directory were pulled from the hub into scratch and deleted afterwards.
- Method: path-limited `git archive` of head and base; the two test files (27 passed, 1 skipped); base and head tools run on a real KV plan with `S | S+'e'` pairs; the lane's two evidence files rebuilt from plan `33aebeb712b4`; 24 source mutations.

## Verdict: APPROVE

The default path is unchanged on real data, the new pair path reproduces the lane's evidence bit for bit, and the stem rule breaks no bus name in either real plan. What is open is test coverage of the second commit and of the CLI option, and one silent no-op (finding 1). None of it blocks.

## Default behaviour (no `--pair`): identical on a real `S | S+'e'` pair

The repo has no full plan with a suffix pair (`plan_c.json` has none, nor has the S81 plan), so I used a real core8n KV plan from the hub (`plan_a5t9_g6v6r3_c2100f_core8n_ace5b3l.json`, sha256 `595abb7d29bc008d`, 15 suffix pairs). Base and head tools were run as libraries on the same input; I compared sha256 of the output ports, lanes, partition types and report.

| Case | Base vs head |
|---|---|
| `seam_repack --S kv3_pv --auto` (target 6, ext 150): 18 ports moved | identical |
| `seam_repack --S kv3_pv --auto` (target 3, ext 1400) | identical |
| `seam_repack --S kv3_pv_v12` and `--S kv3_pv_v5`, both settings (0 moved) | identical |
| `cut_seam_reorder` on `kv3_pv` (`1>0:vport_W_N_vo_d1`), `kv3_pv_v5` and `kv3_pv_v12` (one real cut route each, asked 200 um away) | identical (ports, lanes, partition types, report) |

Nine cases, nine matches.

## New pair path: the evidence is reproducible

Base plan: `plan_s81_formG2g_nonsvc_1203.json`, sha256 `33aebeb712b43bdd...` (293 MB, pulled from the hub read-only).

- `seam_repack --pair svc_hi_dsdv_svc_rs__t4_att,svc_hi_dsdv_svc_rs__t4 --auto --target 3.0 --ext 1400`: 7 ports moved, rest of the plan unchanged. The ops file rebuilt with the lane's own `ops_from` has sha256 `3c90a608cde4b2c8`, equal to `plan_ops_svchi_t4att_seam_repack3_DRY.json`, and the ops list is identical. The pair order does not matter here (both orders give the same result).
- `cut_seam_reorder` with PREF `pairs: {t5: [rs__t5, rs__t5_att]}` and route `1>0:u_rsv_13_Q_p_2`: 1 op, sha256 `2f6fbce01606dd02`, equal to `plan_ops_svchi_t5att_seam_north_DRY.json`. This also exercises the `_p_<n>` stem rule on real data.
- Each of the three svc pairs selects exactly one seam (`svc_9`/`svc_9_att`, `svc_13`/`svc_13_att`, `svc_11`/`svc_11_rs`); each type has one instance, so no other seam is swept in.
- The suffix rule on the same svc type (`--S ...rs__t4`) finds nothing, as the PR says.

## The `_p_<n>` stem rule on real bus names

In the S81 plan 15 window ports and in the KV plan 129 have a source bus `o_<x>_p_<n>` (all `_p_2`); before this PR no route key could reach them. No bus in either plan has the form `o_<x>_p_<n>_p`, which is the only shape the new rule would stop finding. So the rule opens what it is meant to open and closes nothing that exists.

## Findings

### 1. MEDIUM-LOW: a pair (or `--S`) with no seam is a silent no-op

`seam_repack` with two plan types that share no seam, or `--S` on a type with no `S+'e'` partner, returns normally with `moved: 0`, `runs: []` and writes an output plan equal to the input (probe on the real plan, both cases). Nothing says "no seam found". The new guard ("ports moved but no seam found to check") cannot fire: both lookups use the same pair, so no seam means no moves. That is exactly the case a mistyped pair produces. Asked for (follow-up): refuse, or at least print a `NO SEAM` line and exit non-zero, when the lookup finds no seam ports. `cut_seam_reorder` already refuses when a route key finds no port.

### 2. LOW-MEDIUM: test gaps (mutation survivors)

| id | broken | reading |
|---|---|---|
| C03, C04, C05 | stem rule widened: `_p_<n>` anywhere, any trailing `_<n>`, or a stem ending `_p` | the second commit has one positive test and no boundary test. Missing: a stem like `x_2` or `a_p_2_b` must still get `_p` appended |
| C12, C13 | `cut_seam_reorder --pair` not overriding PREF, or dropped entirely | the CLI option is never exercised; the tests and the evidence go through PREF `pairs` in the library |
| C09 | named pair with a piece other than 0 / 1 not refused | untested refusal |
| S03 | the "moved but no seam to check" refusal removed | equivalent (dead guard, see finding 1) |
| S04 | self-check looks the seam up without the pair and the refusal is removed (the state the PR says it fixed) | survives: no test has a named pair whose repack would overlap, so the fixed self-check is not demonstrated |
| S11 | overlap self-check removed | survives; this gap predates the PR |

Red (15): stem rule dropped or always on; pairs ignored; either piece index swapped; pairs entry not validated or equal names; pair ignored in the seam lookup; self-check lookup without the pair (caught by the new refusal); pair types not in the plan; equal names; the three CLI cases of `seam_repack`; seam match loosened to either end.

### 3. LOW

- `seam_repack`'s docstring lists self-checks (gap, grid, density) that the code does not perform; only overlap and immovable-port checks exist. Not new.
- The t4_att evidence re-pins the counted `rs__t4`; the ops note already says a SWAP-ALLOWED row is needed before adoption. That is outside this PR.

## Mutation: 24 applied, 15 red, 9 survived (table above)

## Reproduce

`/tmp/r347/scripts/real_plan_387.py` (`survey`, `default <S>`, `evidence`; needs the plans under `/tmp/r347/ev`, now deleted), `seams_387.py`, `spec_387.py` with `mutate_cwd.py`, `mutation-run-387.log`.
