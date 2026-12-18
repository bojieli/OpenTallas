# PR #246 delta review (2026-12-18)  ADV-STN-SRC-HOP follow-up to #193

Head reviewed: e14db0a8d44027258b555f6e00eafa942efddb57 (gh: OPEN, verified). Diff read against the merged #193 (b5a9a352).

## VERDICT: APPROVE at e14db0a8. No blocking finding. Two LOW notes and one non-blocking observation about the bind gate (below).

## What ran
- Path-limited archive of tools/die_plan/*.py, fixtures/stn_src_hop, physical/common_flow, tools/autopilot, plus physical/die_plan/*/plan_of_record/*.json for the real-plan test (the latter extracted then deleted; it was 970 MB, larger than I expected).
- test_adv_stn_src_hop.py: 52 passed, 0 skipped with the plan_of_record files present (51 passed + 1 skipped without them; the skipped test is test_real_plans_of_record_carry_the_reach_this_check_uses, which passes when run). Not reproduced: the "87 passed / 1 skipped" T3 figure (it must include neighbour test files; I ran only this file).
- 22 mutants on the new source: 19 red, 3 green (listed below). All 7 old survivors I re-ran that apply to the new code are now red.
- Not run: whole die_plan suite, real bind, install-layout dry run (read only: imports unchanged, still tools/die_plan siblings).

## Earlier findings, verified
| my finding | status | evidence |
|---|---|---|
| gate hole (gate on, no bind out) | FIXED | main() passes require_bind=True; mutants `nb -> WARN` red (3 tests), `main without require_bind` red |
| reach threshold 405-810 | FIXED | `reach doubled` mutant now red |
| declared-width mismatch | FIXED | `declared W ignored` red |
| explicit_stage0 offset | SUPERSEDED, correctly | kit_istations.exact_banks:313 calls validate_slot(dict(width, stations=len(regs_um)+1, bit_sites_um, cell)) WITHOUT explicit_stage0; ft_bit_sites.validate_slot:19 then requires len(sites) == stations-1 == len(regs_um). So one bank per regs_um entry is the true contract; the old offset branch was dead, and a mismatched row now becomes UNKNOWN-STATION / "bank-count" instead of a guess. Guards in `_sites` and `src_rows` both red when disabled (T1 confirmed). |
| "d not a wiring expression" UNKNOWN row | FIXED | red |
| hard skip, `types`, `used` filters | FIXED | all three red |
| `__pv*.sv` glob | FIXED | red (2 tests); pv-only module is now judged, and a type with neither file gives UNKNOWN-TYPE (red when dropped). |
| UNSEATED/UNKNOWN stay WARN under gate | DOCUMENTED ("GATE SCOPE") and pinned by test_gate_unseated_and_unknown_stay_warn_by_design. Accepted by design. |
| reach vs die.reach_um | FIXED | REACH-MISMATCH line: FAIL under gate; tolerance, WARN-vs-FAIL, bool, NaN/inf (T4) mutants all red. Absent/non-numeric die.reach_um stays WARN even under the gate (documented). Real plans of record all carry reach_um == 405 (test passes on the real files). |
| new PV-DISAGREE (first-file verdict made visible) | red when removed, and when W is dropped from the signature |
| T2 (FAIL for missing-bind line with gate off is tested) | The test asserts the opposite and correctly: gate off, `require_bind=True` WARNs, only the gate makes it FAIL (test_gate_without_bind_out_refuses_but_advisory_warns). I read T2 as that pair of assertions; fine. |

## Bind-gate consistency question (COORD)
Claim: gate on + no bind out: CLI exits 1, but the plan gate inside the bind (plan_advisory / PRE) returns 0, so a plan's FIRST bind is not refused. Consistent and safe: the PRE runs before rtl/ and bind_report.json exist, so refusing there would block every first bind of every plan on a check that cannot yet run. plan_advisory calls findings() without require_bind, so the line is WARN there; FLAG lines still FAIL through FAIL_KEEP when a bind out exists (rebind). test_pre_run_through_plan_advisory_keeps_missing_bind_warn_under_the_gate pins both halves and the `nb = fail` (refuse in PRE) mutant is red. No false refusal is possible.
Observation (non-blocking, a coverage gap not a defect): a repo-wide grep finds NO caller of the CLI or of findings(require_bind=True) after the bind; the only registered caller is plan_advisory (pre-bind). So case 1 (the real bug class) is enforced automatically only on a re-bind where an earlier bind out sits beside the plan / under the tree (which may be stale: the module docstring says rtl/__pv*.sv is not tied to the current bind_report.json). On a plan's first bind nothing runs the source-seat check unless somebody runs the CLI post-bind with the gate. Recommend a follow-up that wires one post-bind call (with OT_ADV_STN_SRC_HOP_GATE=1) or states in the runbook that the post-bind CLI is manual.

## Remaining LOW items
1. Green mutant `_sites` `0 <= j < len(banks)` -> True: cannot be reached from judged stations (src_rows pre-checks j), but a source register named u_ist_<bus>_<k> with k beyond banks would hit IndexError, which findings() turns into a single "not checked" line (loud, not silent; FAIL under gate). Cosmetic.
2. Green mutant: PV signature whitespace-insensitivity is a leniency only (avoids false PV-DISAGREE); plan_hop j==0 restriction cosmetic.

Files: tools/die_plan/adv_stn_src_hop.py, tools/die_plan/test_adv_stn_src_hop.py.
