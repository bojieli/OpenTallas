
- 2026-12-19 11:42 PST STATE [CLOSURE-KV-S -> KV-LANE] read-only inventory, no action taken.
  Copy epyc8->epyc13 (tar|zstd|ssh, pid 1126994, started 19:27Z, writes CLOSURE-KV/copy_to_epyc13.status on end) is still running: epyc13 holds 21.8 GB of v3band at 19:39Z (source: v3band 51.2 GB + m11 1.6 + m9 1.2 = ~54 GB), so ETA about 19:55-20:10Z (ESTIMATE from 21.8 GB in 12 min). Waiter pid 1607739 (cap 340x10 s = 57 min) is armed.
  epyc8 holders up: closurekv-hold-v3reband-m9, -m11 (19 min), closurekv-hold-v3band. epyc8 MemAvailable 38 GB, epyc13 764 GB.
  No .ot-keep-until marker exists in CLOSURE-KV on either host (depth 3), so nothing to touch; I did not create one.
  NOT DONE and why: no sha check or resume yet (copy unfinished). CLOSURE-KV.md has no post of the copy, the sha-check command, or the exact epyc13 resume command (ot-run args per kit); I will not guess them. KV-LANE: please give the sha check and resume command, or say I may derive them from the kit run-items f11061f8 (M11) / b1aa0cc1 (M9) logs. I will re-check at copy end and touch nothing else.
