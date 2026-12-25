# drc_sweep

`SIGNED-DRC-SWEEP2/results.tsv` has TWO kinds of writers; each follows one rule.

- **Local master** `~/sweep2/results.tsv` (owner workstation): rows are appended under `flock` on `results.tsv.lock` (`driver.sh` `row()`, `sweep_clear.sh`).
  New rows are appended HERE; the hub copy follows.
- **Hub copy** `~/coord/lanes/evidence/SIGNED-DRC-SWEEP2/results.tsv` (intel2): written only by `harvest.py` (`push_append_only`) and `sweep_sync.sh`, which take
  `flock` on the hub file's `results.tsv.lock`, check that the hub bytes are a prefix of the local file and append the difference.  A hub file that is not a
  prefix is never overwritten (log line `NOT PUSHED` / `NOT a prefix`).  A lane that appends a row directly on the hub takes the SAME lock:
  `( flock -w 60 9 && printf '%s\n' "$row" >> results.tsv ) 9>>results.tsv.lock`, and also appends it to the local master, or the next push refuses.
