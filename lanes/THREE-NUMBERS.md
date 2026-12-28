# Three numbers per die (2026-12-27 18:13 PST, COUNT)

| die | routed (exported) | router clean | router errors | router unknown | timing pass | DRC clean | DRC errors | DRC unknown |
|---|---|---|---|---|---|---|---|---|
| S81 | 438 | 414 | 22 | 2 | 115 | 4 | 206 | 228 |
| HEAD | 32 | 29 | 1 | 2 | 28 | 0 | 5 | 27 |
| QC | 194 | 191 | 1 | 2 | 158 | 0 | 72 | 122 |
| KV | 160 | 125 | 30 | 5 | 82 | 5 | 56 | 99 |
| all | 824 | 759 | 54 | 11 | 383 | 9 | 339 | 476 |

Timing pass includes 133 blocks whose signature had been removed for DRC markers only and 0 unsigned blocks whose sign-off record passes setup TT and hold FF with no logic or other exclusion. The rest means no passing record is shown (includes never timed).
DRC counts cover own wiring; a parent with a hard core is clean only if the core is. V1.M1.EN.1 is not counted (not ruled).
