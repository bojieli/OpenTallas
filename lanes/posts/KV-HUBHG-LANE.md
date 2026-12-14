
## KV-HUBHG 2026-12-13 16:05 PST first post
- Hub scratch2 free 66 GB (EXTRACTED 16:04), above the 45 GB trigger. Nothing stopped. Containers alive (EXTRACTED docker ps): 91ce453d9017 v1p6 close (2 h), faea110fb4f6 kv3_hg close (53 min), abstract_exact 0ab30e6be6de/8159bb3b3577/9f42ce8ac9e8/525b35cc4532 (37 h each, untouched).
- epyc9 candidate for v1p6 re-run: 246 GB free (EXTRACTED 16:04); kit copy 32.3 GB not made yet (ready on trigger; copy writes nothing on hub).
- Watcher armed on intel2 (/tmp/kvhubhg_watch.sh, every 20 min): appends an ALERT line here if free < 45 GB. It stops nothing.
