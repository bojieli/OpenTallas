# PR #394 review: clock-leaf rip recipe (eol_ripset `--allow-clock-leaf`, `gate5`, signoff_compare)

- PR: https://github.com/bojieli/OpenTallas/pull/394 (tooling PR c, written from CLOSURE-DRC's README only)
- Head reviewed: `e7aaee3ccb02a1158f6d9bbce7fa49de01654f6a`; merge base with main `774870d96e69`
- Read-only: nothing merged, no PR comment, nothing written on the hub or on any build host. Real data was read with scripts piped over ssh stdin: the record cache on the hub, and the wave's netdiff script and two real outputs on epyc14.
- Method: path-limited `git archive` of the head plus the base `eol_ripset.py`; the two test files (27 passed, 1 skipped); 5 reviewer probes; 34 source mutations.

## Verdict: REQUEST-CHANGES (one blocker, two smaller items)

The default path is unchanged, the planner rule and the credit rule do what the README asks, and the sign-off keys are right. But `gate5` reads a key the real netdiff does not have, so it fails on every real run (finding 1). The leaf classifier follows the README, and I list what a real database can do to it (finding 3).

## (1) Default `eol_ripset` path: identical to main

48 CLI runs, main's script against the head's: the three committed marker sets, four clock assignments each, and four forms (no flag, `--allow-clock`, `ECO_ALLOW_CLOCK=1`, `--block`). Exit code, stdout and every output file are identical. The only difference is one new key in `plan.json`, `"allow_clock_leaf": false`, in all 48. `ECO_ALLOW_CLOCK` and `--allow-clock` behave as before.

## (2) Assumed shapes against real data

### Finding 1, BLOCKER: the netdiff key is `changed_nets`, not `changed`

The wave's producer is `netdiff.py` (epyc14 `SIGN-QC-HEAD-R2/rip_scripts`, called by `rip_unit_w14.sh`). It writes `{"stats": {...}, "nets_a": N, "nets_b": N, "changed_nets": [...], "n_changed": N}`. Two real outputs (`coll_ftc/r1`, `hd_ctl_n/r1`) have exactly those keys. There is no netdiff producer in the repo.

`gate5` reads `netdiff.get("changed", ())`. Probe with the real `hd_ctl_n` shape, where the changed nets are exactly the ripped ones: verdict FAIL (`ripped_not_changed` lists both nets). The same data under the assumed key gives PASS. So the gate fails closed on every real run and cannot be used as written; and when a real run does change an extra net, the report does not name it (`changed_not_ripped` is empty).

Fix: read `changed_nets` (refuse a netdiff that has neither a list of changed nets nor `n_changed`), and add a test built from the real shape. Also untested: the `gate5` command's exit code on FAIL (mutant survives).

For information: in the real `coll_ftc/r1` output 19 nets changed while the stats cover 14. With the correct key the gate would refuse that run, which is what the README asks.

### Sign-off keys: correct

`checks.setup_tt.wns_ps`, `checks.hold_ff.wns_ps`, `checks.drc.count` and top-level `internal_hold.wns_ps` are what `signoff.py` writes (`put("setup_tt", ..., wns_ps=...)`, `put("hold_ff", ...)`, `put("drc", ...)`, schema `opentallas.internal_ff_hold.v1`). Over the 2,254 records of the hub's record cache: `drc.count` is an int in all; TT and hold are numbers in 1,375; `internal_hold.wns_ps` is a number in 1,220; all four are present in 1,220. The 879 records without timing are stage-1 records and read as INCOMPLETE, which is right. A real signed record (`dp_ot_s81sl_kv_leaf__t5`: TT -35.18, hold -87.05, DRC 0, internal FF 0.0) reads all four numbers and passes against itself.

### Finding 2, LOW-MEDIUM: `internal_hold.complete` is not read

`signoff_compare` takes `internal_hold.wns_ps` whatever `complete` says. Probe: a record with `complete: false` and `wns_ps: +3.1` passes. In today's cache no record has an incomplete census with a number (0 of 1,221), so nothing is wrong now, but a truncated census is exactly when the number cannot be trusted. Require `complete is True`, else INCOMPLETE. Also: `checks.drc.verdict` is not read, so a record with verdict FAIL and count 0 passes; say in the docstring that only the count is judged, or read the verdict.

## (3) TT sign convention: correct

With counted TT -38.38: new -38.37 passes; -39.38 (exactly 1.00 worse) passes; -39.39 fails; -39.5 fails; -20 passes. Hold 12.0 to 11.99 fails, equal passes. DRC 1 fails. Internal FF -0.01 fails, 0.0 passes. A record with no timing is INCOMPLETE, exit 2.

## (4) Leaf classification: what a real odb can break

Finding 3, MEDIUM. The classifier is tested with duck-typed fakes only; README test 4 (a real small odb) is skipped. It implements the README rule literally: a load is "buffer-like" when its instance drives a net that is CLOCK-typed or matches the clock name pattern. Probes with fakes that mimic real cases:

| Case | Result | Reading |
|---|---|---|
| buffer whose output net is SIGNAL-typed and not named like a clock (a renamed or gated branch) | leaf | wrong direction: a trunk read as a leaf and ripped |
| three flop loads (Q nets are data) | leaf | right |
| clock-gate load driving a CLOCK net | not a leaf | right |
| flop whose Q net is named `clk_div2` | not a leaf | conservative |
| only a block-pin (BTerm) load, no instance load | not a leaf | conservative; but a net with flop loads plus a BTerm is a leaf, the BTerm is not counted |
| hard macro clock pin as the only load | leaf | probably intended; say so |

The first row is the risk: leaf-ness depends on the driven net's type or name, not on what the load cell is. A check on the load's master (buffer, inverter, clock gate, by cell function or name) in addition to the driven net would close it. Before this is used on a wave, run it once on a real routed database and compare with the known leaf and trunk nets the README names (`clknet_3_2_0_clk_t110` on `slw_hc1__cl68f9248e__cle683a076` must be refused).

## Mutation: 34 applied, 28 red, 6 survived

Red: leaf by name, missing census as leaf, buffer loads ignored, `is_leaf` ignored, only the first clock net judged, flag = every clock net, no-flag ripping a leaf, flag not passed to `plan`; classifier (buffer not counted, sigtype ignored, name ignored, no loads = leaf); gate5 (extra nets, `n_changed`, nothing ripped, ripped but unchanged); signoff_compare (tolerance, inverted, removed, hold worse, hold tolerance, DRC, internal FF twice, INCOMPLETE off, both exit codes, wrong TT key).

Survived:

| id | broken | reading |
|---|---|---|
| G05 | `gate5` FAIL exits 0 | untested exit code; a wave that reads the exit code would pass a failed gate |
| L08 | `--allow-clock-leaf` defaults from `ECO_ALLOW_CLOCK` | the "ignores the env" claim is not pinned for env set without the flag (there `--allow-clock` is on anyway, so the result is the same) |
| C01 | classifier counts output pins as loads | untested |
| C05 | classifier counts the net itself as a driven clock net | untested |
| L05 | zero loads accepted | masked by `is_leaf` in the fixture |
| S10 | a missing new DRC count is not "missing" | then it fails as "DRC None is not 0" instead of INCOMPLETE; never a pass |

## Reproduce

`/tmp/r347/scripts/test_probes_394.py` (run from `tools/die_plan` of the head tree; needs the base `eol_ripset.py` in a second tree and one real record), `netdiff_shape_394.py` and `pick_signoff_394.py` (read-only, piped over ssh stdin), `spec_394.py` with `mutate_cwd.py`, `mutation-run-394.log`. Tree copies and the pulled record are deleted.
