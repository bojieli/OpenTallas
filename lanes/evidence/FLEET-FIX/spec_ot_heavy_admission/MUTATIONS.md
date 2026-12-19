## Mutations (each must turn a named test red; otherwise the test is inert, per memory feedback 12-16)

M1 PEAK_GROWTH_FRAC treated as 0 (charge forced to 0): T2, T4 red.
M2 charge uses rss_now alone (no ceil_peak): T2 red.
M3 charge uses declared but ignores p90 > declared: T1 red (stage2 p90 111 > declared 62).
M4 drop the lock around read+decision (read avail before flock): T5 red.
M5 ledger/charge released by 600 s timer instead of RSS ramp: T4 red.
M6 die jobs not charged into later admissions: T4 red.
M7 refuse condition off by headroom (HEADROOM = 0): T3 boundary row red (use a candidate that fits exactly with headroom, must be refused without).
