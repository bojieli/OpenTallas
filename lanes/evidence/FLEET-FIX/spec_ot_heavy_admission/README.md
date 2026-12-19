# ot-heavy admission fix (FLEET-FIX, COORD R86, 2026-12-19)

Cause of the 17:38:42Z epyc8 earlyoom exhaustion (49 kill signals, 449 GiB RSS): the admission rule charges running jobs no remaining growth (PEAK_GROWTH_FRAC=0 in /etc/ot-heavy.conf) and releases the ledger on a 600 s timer. Replay proves the 17:25 admissions all PASSED the rule as written (not a lock race).

Files:
- replay_epyc8_1725.txt : the replay of the charging rules against admit.log 17:25-17:26Z, with sar and class peaks.
- SPEC.md : evidence, required behaviour R1-R6, tests T1-T6, mutations M1-M7 (full).
- TESTS.md : tests T1-T6 only (copy of the SPEC section).
- MUTATIONS.md : mutations M1-M7 only; each must turn a named test red.
Code lane: implement R1-R5 in /usr/local/bin/ot-heavy-reconcile (gate_locked, ledger_charge) and tools/fleet/ot_admit_ledger.py; smallest config step PEAK_GROWTH_FRAC=1 (owner-set 11-14, needs owner OK); rollback PEAK_GROWTH_FRAC=0. Build the tests against fake /proc/meminfo and a fake running-unit table; run every mutation and show it red.
