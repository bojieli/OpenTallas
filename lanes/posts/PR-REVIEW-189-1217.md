# PR-REVIEW-189-1217 (REVIEW-189, Sonnet, independent)

PR #189, branch claude/fleet-admit-ledger-1217, head 1df5782c06ccb536fd44e50a2e1382d5c9d4b6ed.
Reviewed from a path-limited archive of tools/fleet only (7.9 MB; deleted at the end).

## VERDICT: REQUEST-CHANGES (one blocker: deployment; two should-fix items)

### B1 BLOCKER: ot-heavy-reconcile crashes on every call when installed the way hosts are installed
ot-heavy-reconcile now starts with `import ot_admit_ledger` and `import ot_job_class`. Hosts get the script as a single file:
tools/fleet/install_fleet_host.sh:53 runs `install -m 0755 ot-heavy-reconcile /usr/local/bin/ot-heavy-reconcile`. The PR does not touch the installer.
`ls /usr/local/bin/ot_*` on epyc7 shows none, so the sibling import fails.
Repro (single-file install layout): copy only the PR's ot-heavy-reconcile to an empty dir and run `python3 -I ./ot-heavy-reconcile --gate 48 -- bash x.sh`.
Result: `ModuleNotFoundError: No module named 'ot_admit_ledger'` (line 143).
Effect: the gate dies, ot-heavy falls back to "gate unavailable, plain rule" for EVERY admission, so there is no ledger, no classifier and no figures. The 2-minute cron reconcile dies too.
Fail-open and silent: the fix is disarmed while it looks installed. ot-run is not affected (it is symlinked into the repo release dir, where the siblings exist).
Fix: install the two modules next to the script in install_fleet_host.sh (and any hand install), or inline them; add a test that runs the script from a copy with no siblings.

### S1 should-fix: ordinary jobs stay invisible to the ledger, so ECO against ECO is still the incident
After the classifier change the 96 GB padfix ECO is an ordinary job, and DEFAULT_PRIOS charges only plan/die/bypass.
Replay (the author's gate() harness, avail 130):
 - two bypass binds at 5/64 GB each, ECO 96 asks: NO (130-118 = 12), correct.
 - ECO1 (ordinary, 5/96 GB) running, ECO2 96 asks: OK. With LEDGER_ALL=1 it is still OK in this harness (MemAvailable 39 vs a 16 GB need for the unknown class), so the harness cannot show the real outcome; a real figure needs the live class table.
The 06:25 padfix admission in the incident was a second ECO. After 60 s (SIMPLE_FRESH_S) a ramping ordinary unit is again charged only by the class-peak growth term, the weakness named in the PR background.
test_ordinary_entries_are_not_charged_unless_ledger_all pins this as intended.
Suggest LEDGER_ALL=1 by default, or charging ordinary entries above some size (e.g. >= 32 GB). Not a regression; a gap against the stated incident.

### S2 should-fix: untested or unprotected seams
- The ledger prio comes from `case "$WHY" in PLAN_BYPASS*) ...; PLAN_PRIO*) ...` and from OT_HEAVY_PRIO=plan|die. A die-class job detected by command line only (die_like by DIE_RE / DIE_LEVEL_RE, no env), or one admitted with a WHY prefix of DIECLASS_1125 / DIE-ADMIT, is recorded as `ordinary` and not charged.
- Mutant M15 (break the `PLAN_BYPASS*)` case) survives: the test only greps source text. M14 (ramp seconds forced to 0) and M7 (container_owner_in removed from the adj loop) also survive. See the table.
- PLAN_PRIO (plan_like by command, no env) now computes `avail - ledger`. A strict-bind started right after another bind can miss the floor and wait for die_overcommit_admit (up to DIE_MAX_WAIT_S) where before it was admitted at once. The env path (PLAN_BYPASS) is untouched. Owner rule 11-24 says die-level is never queued; this is a small new queueing path. Make the PLAN_PRIO branch ignore the ledger, or accept it explicitly.
- The gate subtracts the ledger and then also the SIMPLE_PEAK growth of the same running die units (peak_reserve covers all running units): double charge, over-conservative for at most 600 s; not a deadlock.

## Answers to the review questions

(2) Can the ledger break admission? No deadlock found.
- Stale or dead entries: charge is 0 once now >= expire (admit + 600 s), and for a unit with no scope after 120 s. Bounded at 600 s, never forever.
- Corrupt ledger: parse() skips malformed lines (replayed with NUL bytes, short lines, nan fields): fails open to plain MemAvailable. A `nan` declared size gives no charge. A forged entry (declared 1e9, expire far future, live unit) does block non-bypass admission until its expiry: /var/tmp/ot-heavy is world-writable (1777), so any local user can do it; low risk, noted.
- Partial write: one O_APPEND os.write of one short line; the reader drops a cut first line. Fine.
- Growth: rotates at 4 MB to .1 under admit.lock; the reader reads the last 256 KB only. If the file belongs to another user the append/rotate fails with EPERM, ot-heavy ignores it (`2>/dev/null || true`) and the ledger is silently off for that user (epyc7 /var/tmp/ot-heavy has 91k ubuntu-owned files, 7 root). Disk full: same, fail open. No ledger file exists on epyc7 yet (not installed).
- Clock skew: absolute ts + 600; a step back extends the charge by the step; bounded.
- Lock contention: --ledger-add starts the ~3k-line Python while holding admit.lock, so each admission pays one more interpreter start. Minor.
- Over-charge: when a job's memory lives in a container outside the scope and use.<unit> is not yet written, the charge stays at the full declared size for up to 600 s. Conservative only.

(3) Classifier narrowing. The only patterns removed from PLAN_DEFAULT_RE are late-eco, `eco*.sh`, eco_loop.py, `eco ... --from grt`. I diffed old and new over every .sh/.py/.tcl name in origin/main (71.7k names): 24 distinct basenames flip from plan to ordinary, all ECO scripts (e.g. physical/die_plan/qwen_kvsys/cores/harden/eco/run_eco.sh, tools/die_plan/eco_loop.py, tools/s81_head/head_post_route_eco.sh, tools/closure_loop/vtswap_eco.sh, results/die_head_45_1030/eco6/run_eco6.sh). None is a bind/gate/compose/g0/chain script. Die-level jobs keep their own path (DIE_LEVEL_RE, unchanged, now one shared copy). PLAN_BYPASS is env-only (bypass_like) and unchanged.
Pre-existing, not caused by the PR, but relevant to rule 11-24: these real script names match neither PLAN_DEFAULT_RE nor DIE_LEVEL_RE: `run_bind.sh` (27 copies), `run_gate.sh` (16), `chain_d4g0.sh` / `chain_r6.sh` style names (the regex wants letters then digits before .sh), `g0c.sh`, `g0only.sh`, `run_bind_*.sh`, `launch_strict_trial.sh`. They reach the gate as ordinary unless the launcher passes --priority plan|die. ot-run now also treats a plan_default() text as plan (placement at once, PREFER_DIE): behaviour change, harmless.

(4) OOM ranking. Ran victim_adj on the PR's epyc7 table: order by adj + 1000*RSS/1007 gives eco_pad, eco_reroute first; route_cuts and v6_drt (late stage, adj 0) last; the 86 GB / 148 min GRT is after the ECOs. Test passes. Incident job: a 47 GB eco_pad (cmdline eco_pad.tcl, not LATE_RE) gets adj 360 / 255 / 189 at 20 / 60 / 120 min versus 472 for a fresh 96 GB padfix at 3 min, so the young big one dies first. Lowering is not applied to anything that must go first: late stage 0, plan marker -999 (PLAN_ADJ), anything outside [0,800] untouched. The new plan.job marker for gate-classed plan/bypass jobs only widens protection. Caveat: ranking is age x RSS only, so a restarted job with long sunk work but small age is cheap to kill (AGECREDIT exists for resubmits).

(5) Replay of 06:05-06:25 (harness; binds at 5 GB of 64 each, bypass entries): avail 130 -> NO; 200 -> OK (200-118 = 82 >= headroom); 260 -> OK. So the 96 GB ECO queues while the binds are unramped, as claimed. The real 06:22 figures were not replayed (no full admit.log/meminfo of that morning), live conf (CHARGE_STATED=1, real class table) not used.

(6) Tests. Ran from the path-limited archive: test_ot_admit_ledger_1217 (24), test_ot_heavy_simple_peak (19), test_ot_oom_age (23, 2 skipped): all pass.
Mutants (16, mine, run on those 3 suites): killed 13, survived 3.
| mutant | result |
| M1 expiry ignored | RED |
| M2 charge declared without subtracting current | RED |
| M3 grace forever | RED |
| M4 bypass not charged | RED |
| M5 ledger not subtracted from avail | RED |
| M6 bypass marker removed | RED |
| M7 container_owner_in removed from adj loop | SURVIVES |
| M8 small-victim cap removed | RED |
| M9 late-stage floor removed | RED |
| M10 eco regex restored | RED |
| M11 LEDGER default off | RED |
| M12 --ledger-add dropped | RED |
| M13 plan marker for gate-classed plan removed | RED |
| M14 ramp seconds forced to 0 | SURVIVES |
| M15 `PLAN_BYPASS*)` prio case broken | SURVIVES |
| M16 figures tail removed | RED |

## Checked on epyc7 (read-only)
md5 of /usr/local/bin/ot-heavy 4e3200de..., ot-heavy-reconcile 5f2f4171..., ot-oom-age 532a89da... equal origin/main (not the PR). /usr/local/bin/ot-run does not exist there. Nothing installed or changed.

## Not run
Live install, the other ~978 related tests and the 21 failures on main, a real admit.log replay with live conf and class table, ot-run end to end.
