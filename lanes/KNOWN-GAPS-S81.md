# Known gaps of the first S81 system (kept by COORD)

| Nr | Date | Gap | Effect | Cure | Owner | State |
|---|---|---|---|---|---|---|
| 1 | 26 Dec 2026 | T29.1: fault bits of the stage dies don't reach the host (HOST_EXIT off, end report not held) | host rule 4 can't be carried out; a wrong token can go out unnoticed | HOST_EXIT on in a second version of the HEAD control block; seqhost holds the end report (#1754, T30) | S81-RTL-MAIN | simulation due 27 Dec 16:00, then build |
| 2 | 26 Dec 2026 | Selected rows: 64 per channel, not a proven upper limit; fault at row 49 / 65 not simulated | more rows would need the fault check of gap 1 | simulation of rows 49 and 65 | SVC-RTL | due 27 Dec 20:00 |
| 3 | 26 Dec 2026 | T29.1: seqhost ignores host words from the ring; a missing or old template gives wrong commands without a fault bit, templates can't be read back | only the load tool checks completeness (#1753, draft) | T30 seqhost with checksum | S81-RTL-MAIN / SVC-RTL / XS4-RTL | T30 |
| 4 | 26 Dec 2026 | 64 selected rows per channel cost up to 38,684 clocks (about 32 us) per token, calculated for 38 jobs with 512 rows selected | speed only | step down to 48 after the row 49 proof AND with gap 1 closed | SVC-RTL | after 27 Dec 20:00 |
