# RECEIPT-GUARD work notes (2026-12-18)

PR #315 https://github.com/bojieli/OpenTallas/pull/315, branch claude/receipt-guard-1218, head d1e5b28685652b894a1298c6dc39dfc056282730 (sparse worktree /tmp/receipt-guard on the workstation). Awaiting an independent reviewer; NOT merged by this lane.

Files: tools/die_plan/route_bind.py (extended, no second tool), tools/die_plan/test_route_receipt_guard.py (new, 19 tests), tools/die_plan/test_route_bind.py (one fixture log line).

Design: router entries now carry written_by=route_bind, report, report_sha256, violations, obstructions. fault() refuses: wrong/missing writer; missing/changed/empty-unvouched/table-less report; report_sha256/violations/drc not matching the file; a report citing an obstruction the entry says the db lacks. refusals() puts each (field, file) in the sign-off binding record (route.binding.receipt_refusals); find_receipt keeps skipping other-sha entries. A refused receipt is not believed, so the sign-off measures instead (owner rule: binding is a measurement, never a gate). `route_bind.py check --odb X --image IMG` = check-only pass (counts blockages in the container, raises on >0, router iteration 0 on a copy, writes the receipt).

Existing records: signoff.json bindings (kind record) read as before; w457/w517/ctl_repair4_leaf/w2104 SIGNED records untouched. Hand receipt files beside a db, and tool receipts written before this PR (no written_by), are not believed for NEW sign-offs, so a re-sign without an earlier record re-measures.

Mutation: 17 mutants, 17 killed, 0 survived.

Limits: same-uid lane can forge route_binding.json incl. written_by (detective only). Obstruction rule trusts the entry's count; the srcs obstruction pattern and the "Number of violations = 0" log line are not verified against a real OpenROAD report/log. The wave-script change (drop OBS, call route_bind.py check) is the QC-DRC-REPAIR2 recipe owner's and is not in this PR. autopilot/test_routed_tier.py not collectable in the sparse tree (record_meta); other receipt-related suites pass.
