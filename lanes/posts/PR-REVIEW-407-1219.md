# PR-REVIEW-407 (1219) -- placer_density: placer-printed density vs OT_PLACE_DENSITY (P19)
Head reviewed: add9af8aa356fce880114ed769ad10ff0054541d (base = main 60e92edae0a6). Python 3.10.

VERDICT: APPROVE (with notes; it is not wired, so it blocks nothing today).

1. Diff / claims: 2 NEW files only (tools/autopilot/placer_density.py +96, test_placer_density.py +90); no existing module touched. Claims true: four outputs PASS / FAIL (rc 3) / NOT MEASURED (rc 0) / NOTE; numeric compare via %g; request = provenance OT_PLACE_DENSITY else config line; not wired (nothing imports it).
2. Tests: 11 pass at head (new file; no base counterpart; no touched modules or ledgers; the gen_phys OT_PLACE_DENSITY consumer is unchanged).
3. Mutation (16 mutants): 14 RED / 2 SURVIVE. RED: fail never, targets ignored, commands ignored, != inverted, not-measured->pass, no-log->pass, nothing-requested ignored, rc always 0, rc inverted, string compare, provenance ignored, command regex dropped, target regex dropped, OT_GPL_SPARSE prefix dropped. SURVIVE: config.mk last-match -> first-match (generator guarantees exactly one line, benign); logs[-1] vs logs[0] when several dp_* dirs exist (untested multi-log case).
4. Fail-closed: FAIL is rc 3, but NOT MEASURED and NOTE exit 0; a caller testing rc alone treats unmeasured as pass (the printed line says otherwise). Whoever wires it must key on the text, or give NOT MEASURED a non-zero rc when a log is expected. A corrupt provenance JSON silently falls back to the config line. No staleness check (log older than the config). Flows it can block: none now (unwired).
5. Real-data check (read-only, epyc7): ran the head script against 37 existing kits that have a 3_3_place_gp.log: 30 PASS, 7 NOTE (no density requested), 0 FAIL, 0 NOT MEASURED, consistent with the PR's "0 mismatches". It does not answer whether fence-bearing types ignore the knob (no kit generated with the knob yet), as the PR itself says.
The congestion-iterations pair rule is in PR #402, not this PR.
