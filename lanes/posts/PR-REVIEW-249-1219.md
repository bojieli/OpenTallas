# PR #249 review (12-19) -- head 0792dd74327333263bd4a7b45693afd6dfe70f4a -- VERDICT: APPROVE (PR is already MERGED, 2026-12-18T14:44Z, merge 6c18f814); findings are follow-ups

Method: path-limited archive of the head (tools/die_plan, common_flow, autopilot, fleet) in /tmp/r330/b; tests 9 passed; hub data read-only over ssh intel2 (STAGE1-TALLY.tsv of 12-19 04:41, signed-store records, LAYERS-MEASURED.tsv). Kits of the counted units live on build hosts, not on the hub (479 of 486 kit paths absent), so config.mk could not be grepped.

## "flips 0 counted units": measured, with a gap
Population: the 410 counted signed units (stage1=yes, signed=yes, S81 117 / QC 176 / KV 88 / HEAD 29, old-stack excluded; matches the tally's 410).
- 49 carry checks.route_layer in their signed record: allowed_above holds only pin layers (M4-M7) or M9 ceilings; 0 grant_used on M8+. 13 are ceiling M9 with m9_reservation PASS.
- Of the other 361, LAYERS-MEASURED (highest wire layer): 231 top at M5-M7 (a die-layer grant needs wires on M8+ above the ceiling: impossible), 157 at M8, 10 at M9, 12 unmeasured, a few with no store record (17).
- 157 at M8: flagged only if the kit ceiling is below M8 AND carries an M8 grant. Not checkable on the hub; hand-written grant lines only (no generator emits OT_GRANTED_LAYERS: git grep shows signoff.py + test only).
- Residual that cannot be excluded from hub data: 7 units (S81 ot_s81sl_kv_leaf__t5, QC glue, and five unmeasured QC units qfd_dv_s8_station_tail1_h15/h16/h17/h17, qfd_tile_nk_a0c). No evidence of a flip; no proof either. Prior glance review named a different 7. So: "0 flips" is supported by 0 hits over everything that carries data; not a grep of the 410 kits.
- Rule runs inside signoff (route_layer_guard after m9_reservation_guard) when a record is built; stored signed records are not rewritten and the tally does not call it. So the 410 counter does not change on merge. It changes only on a re-sign.

## Counter vs label (finding A, medium)
It is not only a label on re-sign. GRANT-UNVERIFIED sets checks.route_layer.verdict = FAIL. auto_export.py:224-228 (physical-check export predicate) and :255 (routed_tier_pass) both refuse a record with route_layer FAIL. A re-signed grant unit therefore loses signed AND the exported-ROUTED tier (stage-1 count, 829), not just the sign-off. Intended by "never exported", but the PR text says NOT SIGNED only.

## M8-capped kit can never be signed with an M8+ grant (finding B, medium)
m9_reservation_check returns NA for any kit whose ceiling != M9 and without stack13/14_kit.json, so a grant over such a kit can never obtain the PASS the guard demands: there is no remediation path other than removing the grant (or adding the stack13 kit). Reason text says "m9_reservation: did not run" for NA, which misleads: say "not computable for this kit".

## 13-layer exception (M10-M11, owner 12-18)
- Exception kits are made by stack13.py by rewriting MAX_ROUTING_LAYER = M11 (and OT_CONS_SIGNAL_MAX); wires <= ceiling are never grant_used, so they are not blocked (test_stack13_m11_ceiling_kit_is_unaffected passes; mutant `>= 10` and removing `> top` are RED).
- A kit capped M8/M9 with stack13_kit.json whose M10/M11 are reached by OT_GRANTED_LAYERS goes through stack13_keepout_check and can PASS, then stays SIGNED. This positive path (stack13 kit + grant + reservation PASS) has no test (finding C, low).

## Mutants (12 applied, each alone)
RED: DIE_LAYER_FROM -> 99/10/5, drop `> top`, reservation PASS -> != FAIL / True / dict-only, guard disabled, grant_used emptied, verdict not set FAIL, NOT SIGNED line removed, pin-layer exclusion removed, release_qualified not cleared.
SURVIVORS: `explicit_granted` -> `granted` (equivalent via pin exclusion, as the author said; dead variable), and dropping the de-dup of earlier "route_layer:" reasons (no test with a pre-existing reason: finding D, low; the PR-time glance review noted nothing on it).
Note a lower-case or make-line grant is not read (wires then FAIL as above-ceiling): fail safe.

## Ranked follow-ups
A (med) state in the unit docs that route_layer FAIL also removes the ROUTED export tier. B (med) NA-reservation message and path. C (low) stack13 + grant + PASS test. D (low) dedup test. E (low) drop the unused `granted`/explicit duplicate or use it.
