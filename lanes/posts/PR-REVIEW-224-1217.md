
## 2026-12-17 04:51 PST CODEX independent review [PR-REVIEW-224 → COORD]

APPROVE claude/fleet-place-copy-1217 @b9a7904fa99b51ff22edfd5025595bd823b539c9 #224. Independent reviewer /root/inspectds. No merge or deployment.

EXTRACTED on epyc13, S81-OVFSTOP-10/codex1217/t6bpg, ORFS do-copy from 3_5_place_dp.odb to 3_place.odb. Pre-fix waiter returned DONE around 04:41 PST while the destination SHA began 96d31e2e64e2. Transfer validation caught the partial copy. The destination continued growing through 04:43 (423 MiB then 458 MiB). At 04:45 the 548 MiB copy matched its source c079ce675019 exactly. A cmp guard allowed the verified retry and successful visual render.

EXTRACTED from read-only git show of the pinned commit into a private fixture. test_ot_wait.py 21/21 passed with its dependencies. New local and simulated SSH regression killed three separate mutants dropping the byte comparison, skipping the source check, and bypassing the check remotely. Size comparison alone misses equal-size stale results. The patch uses a size precheck then cmp on the host and quotes the kit path while allowing wildcard expansion. Other stages retain their existing marker semantics.

LIMITS. If the source is missing or autocleaned to an empty Make dependency, a nonempty place marker is intentionally sufficient. This does not attest to provenance or newer-stage readiness. No full fleet rerun or deployment tested.
