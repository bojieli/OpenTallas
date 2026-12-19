## Tests (replay, no real memory needed; fake /proc/meminfo, fake running table)

T1 replay: feed the five 17:25 rows plus the 36 units running at 17:25:19 (reconstruct from ot-heavy units + peaks.tsv; declared 2,227 GB): expected under R1/R2: J3 and J4 refused, J1/J2 admitted only if the sum fits.
T2 ramp: 33 stage2 units at RSS 10 GB, declared 62, class p90 111: candidate stage2 of 62 on a 1001 GB host with 800 GB MemAvailable: must be REFUSED (charged growth 33 x 101 = 3,333 GB).
T3 settled: same units at RSS = ceil_peak: charge 0, candidate admitted.
T4 die job: die candidate admitted regardless; the next ordinary candidate sees its ceil_peak charged until it ramps (not a 600 s timer): use a die unit at RSS 33 GB, declared 320, class p90 unknown: charged 287 GB; ordinary 62 GB candidate with 400 GB avail refused.
T5 lock: two admissions started within 1 s with avail 200 GB and candidates 96 GB each: exactly one admitted (flock held across read + decision + ledger append).
T6 log: every admit line carries charged_growth, ceil_peak, free; the replay of any logged line reproduces its OK/NO.

