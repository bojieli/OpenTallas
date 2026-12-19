# SPEC: ot-heavy admission must charge the ramp of running jobs (FLEET-FIX, COORD R86, 2026-12-19)

## Evidence (replay saved at epyc7 /srv/opentallas-scratch2/claude/FLEET-FIX/replay_epyc8_1725.txt)

epyc8 (1,001 GB host), admit.log 17:25:19-17:26:22Z. Rule as written (ot-heavy-reconcile gate_locked, SIMPLE_PEAK path):
free = MemAvailable - ledger - INV_HEADROOM_GB(48) - grow ; admit iff free >= declared --mem.

| job | declared | avail | ledger | grow | free | margin |
|---|---|---|---|---|---|---|
| J1 gbind_armL | 96 | 419 | 83 | 71 | 217 | 121 |
| J2 stage2 | 62 | 432 | 154 | 71 | 159 | 97 |
| J3 stage2 | 51 | 431 | 215 | 71 | 97 | 46 |
| J4 stage2 | 94 | 439 | 218 | 71 | 102 | 8 |
| J5 CLOSURE-KV (die class, not gated, owner rule 11-24) | 320 | 406 | 291 | 0 | n/a | n/a |

Finding 1: admission was already serial under admit.lock and already charged earlier admissions (ledger 83,154,215,218,291). The premise "each candidate reads free memory alone" is FALSE; the premise "sum of declared vs available" is not the rule.
Finding 2: it was not a lock race. All admissions passed the rule as written.
Finding 3 (the cause): `grow` was 71-74 GB while the host ramped ~689 GB of anonymous memory in 10 min (sar: 17:30 anon ~319 GB, 17:40 anon ~1008 GB; earlyoom fired 17:38:42 at 2.98% free). PEAK_GROWTH_FRAC=0 (owner 11-14 "expected-growth reserve deleted"): running jobs are not charged their remaining expected growth. At 17:38:42: 41 running units, 2,807 GB declared on a 1,001 GB host, 33 stage2 (2,007 GB declared). The five new admissions explain at most 121 GB (18%) of the ramp; the rest is earlier jobs ramping or outgrowing their charge. stage2 class: n=8, peak p50 91 / p90 111 / max 127 GB vs 51-94 declared.
Finding 4: the ledger releases on a 600 s timer (LEDGER_RAMP_S), not when the job has ramped; J5's entry expired at 17:36:22 and a 53 GB stage2 was admitted 17:36:29 seeing ledger 0.
Unmeasured: per-process RSS 17:25-17:38 (sar is 10-min), build stage of each job, actual size of J2-J4.

## Required behaviour

R1. At admission, under the existing admit.lock, charge for EVERY running unit (all classes, including die/plan) its remaining growth:
    charge(u) = max(0, ceil_peak(u) - rss_now(u)), ceil_peak(u) = max(declared(u), p90 completed peak of u's class when n >= PEAK_MIN_N, else declared(u)).
    A unit admitted less than LEDGER_RAMP_S ago and with no scope yet is charged ceil_peak(u) in full.
R2. Admit a gated (non-die) job iff MemAvailable - sum(charge) - HEADROOM >= ceil_peak(candidate). Refuse otherwise (wait), never admit "because the old rule passes".
R3. Die/plan jobs still are never queued (owner rule 11-24), but their ceil_peak is charged into R1 for every later admission, and they are logged with the same figures; a die job that would not fit under R2 writes one DIE-BURST WARNING line (existing mechanism).
R4. The charge of a unit ends when its RSS reaches ceil_peak or it exits, not on a timer.
R5. admit.log line adds: charged_growth=<GB> ceil_peak=<GB> free=<GB> so the decision is replayable.
R6. Knob: PEAK_GROWTH_FRAC (existing, now 0) set to 1 in /etc/ot-heavy.conf is the smallest configuration step; the code change is R4/R5 and applying R1 to die/plan units. Rollback: PEAK_GROWTH_FRAC=0.
Cost estimate (rough, not measured): (1001-48)/111 = ~8 stage2 jobs at once vs 33 running before the exhaustion; declared-only charging would still allow ~14. Owner must accept the lower concurrency (owner 11-14 chose admit-as-soon-as-possible; today's kills show the cost).

## Tests (replay, no real memory needed; fake /proc/meminfo, fake running table)

T1 replay: feed the five 17:25 rows plus the 36 units running at 17:25:19 (reconstruct from ot-heavy units + peaks.tsv; declared 2,227 GB): expected under R1/R2: J3 and J4 refused, J1/J2 admitted only if the sum fits.
T2 ramp: 33 stage2 units at RSS 10 GB, declared 62, class p90 111: candidate stage2 of 62 on a 1001 GB host with 800 GB MemAvailable: must be REFUSED (charged growth 33 x 101 = 3,333 GB).
T3 settled: same units at RSS = ceil_peak: charge 0, candidate admitted.
T4 die job: die candidate admitted regardless; the next ordinary candidate sees its ceil_peak charged until it ramps (not a 600 s timer): use a die unit at RSS 33 GB, declared 320, class p90 unknown: charged 287 GB; ordinary 62 GB candidate with 400 GB avail refused.
T5 lock: two admissions started within 1 s with avail 200 GB and candidates 96 GB each: exactly one admitted (flock held across read + decision + ledger append).
T6 log: every admit line carries charged_growth, ceil_peak, free; the replay of any logged line reproduces its OK/NO.

## Mutations (each must turn a named test red; otherwise the test is inert, per memory feedback 12-16)

M1 PEAK_GROWTH_FRAC treated as 0 (charge forced to 0): T2, T4 red.
M2 charge uses rss_now alone (no ceil_peak): T2 red.
M3 charge uses declared but ignores p90 > declared: T1 red (stage2 p90 111 > declared 62).
M4 drop the lock around read+decision (read avail before flock): T5 red.
M5 ledger/charge released by 600 s timer instead of RSS ramp: T4 red.
M6 die jobs not charged into later admissions: T4 red.
M7 refuse condition off by headroom (HEADROOM = 0): T3 boundary row red (use a candidate that fits exactly with headroom, must be refused without).
