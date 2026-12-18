# PR #193 independent re-review R2 (2026-12-18)  ADV-STN-SRC-HOP

State: ALREADY MERGED. Merge commit b5a9a352 (head f3fea65e, base main). COORD approved f3fea65e on 12-17 01:17 (posts/KV-PV-REBUILD.md:648). I reviewed the merged tree.
Ran: path-limited git archive of tools/die_plan/*.py, the stn_src_hop fixtures, physical/common_flow and tools/autopilot (the conftest cone), about 55 MB, synthetic fixtures only. Deleted afterwards.
Tests: test_adv_stn_src_hop.py 36 passed (plain pytest; python -I not usable here as pytest is a user-site install). 32 mutants defined on adv_stn_src_hop.py, 31 applied (1 pattern did not match).
Not run: whole die_plan suite, real kits, live bind, install-layout dry run (read only).

## VERDICT: APPROVE (merged state acceptable; the advisory contract holds). Follow-up PR recommended for the test gaps and the gate hole below.

## Claims vs evidence
- Root cause, per-source split, per-bit worst hop, UNSEATED = unknown not clean, plan-seat-wins plus SEAT-DISAGREE, ZERO/UNDER-STAGED via hop law: code matches the PR body. 19 mutants red (worst->min, partly-seated OK, unresolved row, prev skip, dedup, gate prefix, gate not-checked, measured seat, disagree, credited, unstaged, bit_sites, MSB order, source-bit offset, gate truncation, bad seats file, missing rtl, UNKNOWN-ROW, plus one more).
- The wire_pipe.hop_need fallback in _hop_need is numerically identical to the real function (checked in source), so that silent fallback changes nothing. The cbc_rules REACH_GATE_UM fallback (405) equals the default.
- Install layout: sibling imports go through sys.path.insert of the script dir; wire_pipe / cbc_rules / adv_hop_gap are die_plan siblings and the fallbacks cover absence. Nothing outside tools/die_plan is imported (only the test conftest needs physical/common_flow and tools/autopilot).

## Findings (ranked)
1. MEDIUM, gate hole. With OT_ADV_STN_SRC_HOP_GATE=1 and no strict bind out, the whole source-seat check (the actual bug class) is skipped. The line is only `WARN ... not checked: no strict bind out`, and main() exits 0. A gated run can pass without checking case 1. The only test, test_no_bind_out_names_the_gap, runs without the gate, so the behaviour is unpinned. Decide: FAIL under gate, or document it.
2. MEDIUM, inert guards (mutant survives, real behaviour, no test):
   - reach threshold: `worst > reach` -> `worst > 2*reach` stays green. No test has a hop between 405 and 810 um or exactly 405. The boundary is untested.
   - declared-W mismatch (`declared != W` -> never) is green. The PR table claims B2 covers a declared W mismatch, but only the unresolved-bits half is tested.
   - explicit_stage0 offset (`is True and` -> False) is green. B1 claims the bank-j offset, but no fixture sets explicit_stage0.
   - "d is not a wiring expression" UNKNOWN-STATION row dropped: green (B4 claims it).
   - `hard` partition types skipped, the kw `types` filter and the `used` filter: all green.
   - `__pv*.sv` glob dropped: green. The dedup test passes with only the base file, so a pv-only module is untested.
   - plan_hop only for j==0: green (cosmetic).
3. LOW, equivalent mutants (no action): leg `L > reach` is redundant with need>k; main() `gate_on() and` is redundant (FAIL lines exist only under the gate).
4. LOW. Under the gate UNSEATED/UNKNOWN stay WARN by design (stated in the PR). A plan whose source registers lack seats (the v6e vport case without the seats file) passes the gate with 0/256 seated. Fine for advisory; note it for anyone promoting the gate.
5. LOW. Reach comes from cbc_rules.REACH_GATE_UM, not the plan's die.reach_um (wire_pipe.plan_hop_limit). Equal today (405); it would diverge if a die set another reach.

## Mutation table (RED = a test fails)
GREEN: reach x2; declared-W; hard skip; main exit (equiv); leg L>reach (equiv); explicit_stage0; plan_hop j==0; pv glob; hop_need fallback (equiv); used filter; types filter; no-d UNKNOWN.
RED: the other 19 applied.

Files: tools/die_plan/adv_stn_src_hop.py, test_adv_stn_src_hop.py, plan_advisory.py (CHECKS, FAIL_KEEP).
