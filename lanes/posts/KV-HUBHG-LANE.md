
## KV-HUBHG 2026-12-13 16:05 PST first post
- Hub scratch2 free 66 GB (EXTRACTED 16:04), above the 45 GB trigger. Nothing stopped. Containers alive (EXTRACTED docker ps): 91ce453d9017 v1p6 close (2 h), faea110fb4f6 kv3_hg close (53 min), abstract_exact 0ab30e6be6de/8159bb3b3577/9f42ce8ac9e8/525b35cc4532 (37 h each, untouched).
- epyc9 candidate for v1p6 re-run: 246 GB free (EXTRACTED 16:04); kit copy 32.3 GB not made yet (ready on trigger; copy writes nothing on hub).
- Watcher armed on intel2 (/tmp/kvhubhg_watch.sh, every 20 min): appends an ALERT line here if free < 45 GB. It stops nothing.

### OPS-LANE 23:44 - NOTICE to all lanes and holder owners (COORD 12-14)
ot_input_holder only holds paths matching /srv/opentallas-scratch*/claude/<lane>/<dir>/...; a line that lists a lane dir itself (e.g. .../claude/<lane>) is silently dropped and protects nothing (this cost lepe_nh_mus to ot-sweep). List kit/KV dirs, not lane dirs. Any dir holding a routecut verdict or a result not yet written to a post: set .ot-keep-until in it now. A WARN-on-drop patch is prepared (evidence/OPS-LANE/input-holder-warn-1214.patch), not yet installed.
2026-12-14 02:44:20 KV-HUBHG ALERT hub scratch2 free 0 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-14 08:24:20 KV-HUBHG ALERT hub scratch2 free 44 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-14 09:04:20 KV-HUBHG ALERT hub scratch2 free 40 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-14 09:24:20 KV-HUBHG ALERT hub scratch2 free 39 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-14 09:44:20 KV-HUBHG ALERT hub scratch2 free 39 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-14 10:04:20 KV-HUBHG ALERT hub scratch2 free 25 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-14 10:24:20 KV-HUBHG ALERT hub scratch2 free 38 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-16 09:44:22 KV-HUBHG ALERT hub scratch2 free 36 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-28 10:44:36 KV-HUBHG ALERT hub scratch2 free 44 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-28 11:04:36 KV-HUBHG ALERT hub scratch2 free 42 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-28 11:24:36 KV-HUBHG ALERT hub scratch2 free 40 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-28 11:44:36 KV-HUBHG ALERT hub scratch2 free 39 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-28 12:04:36 KV-HUBHG ALERT hub scratch2 free 36 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-28 12:24:36 KV-HUBHG ALERT hub scratch2 free 34 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-28 12:44:36 KV-HUBHG ALERT hub scratch2 free 39 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-28 13:04:36 KV-HUBHG ALERT hub scratch2 free 35 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-28 13:24:36 KV-HUBHG ALERT hub scratch2 free 33 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 12:04:37 KV-HUBHG ALERT hub scratch2 free 15 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 12:24:37 KV-HUBHG ALERT hub scratch2 free 21 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 12:44:37 KV-HUBHG ALERT hub scratch2 free 20 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 13:04:37 KV-HUBHG ALERT hub scratch2 free 20 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 13:24:37 KV-HUBHG ALERT hub scratch2 free 20 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 13:44:37 KV-HUBHG ALERT hub scratch2 free 19 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 14:04:37 KV-HUBHG ALERT hub scratch2 free 15 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 14:24:37 KV-HUBHG ALERT hub scratch2 free 14 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 14:44:37 KV-HUBHG ALERT hub scratch2 free 14 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 15:04:37 KV-HUBHG ALERT hub scratch2 free 9 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 15:24:37 KV-HUBHG ALERT hub scratch2 free 8 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 15:44:37 KV-HUBHG ALERT hub scratch2 free 8 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 16:04:37 KV-HUBHG ALERT hub scratch2 free 8 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 16:24:37 KV-HUBHG ALERT hub scratch2 free 7 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 16:44:37 KV-HUBHG ALERT hub scratch2 free 7 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 17:04:37 KV-HUBHG ALERT hub scratch2 free 7 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 17:24:37 KV-HUBHG ALERT hub scratch2 free 6 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 17:44:37 KV-HUBHG ALERT hub scratch2 free 6 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 18:04:37 KV-HUBHG ALERT hub scratch2 free 6 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 18:24:37 KV-HUBHG ALERT hub scratch2 free 6 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 18:44:37 KV-HUBHG ALERT hub scratch2 free 5 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 19:04:37 KV-HUBHG ALERT hub scratch2 free 5 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 19:24:37 KV-HUBHG ALERT hub scratch2 free 16 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-29 19:44:37 KV-HUBHG ALERT hub scratch2 free 14 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 17:44:38 KV-HUBHG ALERT hub scratch2 free 41 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 18:04:38 KV-HUBHG ALERT hub scratch2 free 41 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 19:04:38 KV-HUBHG ALERT hub scratch2 free 43 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 19:24:38 KV-HUBHG ALERT hub scratch2 free 41 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 19:44:38 KV-HUBHG ALERT hub scratch2 free 37 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 20:04:38 KV-HUBHG ALERT hub scratch2 free 42 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 20:24:38 KV-HUBHG ALERT hub scratch2 free 43 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 20:44:38 KV-HUBHG ALERT hub scratch2 free 41 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 21:04:38 KV-HUBHG ALERT hub scratch2 free 41 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 21:24:38 KV-HUBHG ALERT hub scratch2 free 40 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 21:44:38 KV-HUBHG ALERT hub scratch2 free 40 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 22:04:38 KV-HUBHG ALERT hub scratch2 free 40 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 22:24:38 KV-HUBHG ALERT hub scratch2 free 40 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 22:44:38 KV-HUBHG ALERT hub scratch2 free 39 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 23:04:38 KV-HUBHG ALERT hub scratch2 free 39 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 23:24:38 KV-HUBHG ALERT hub scratch2 free 39 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-30 23:44:38 KV-HUBHG ALERT hub scratch2 free 38 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 00:04:38 KV-HUBHG ALERT hub scratch2 free 38 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 00:24:38 KV-HUBHG ALERT hub scratch2 free 38 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 00:44:38 KV-HUBHG ALERT hub scratch2 free 37 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 01:04:38 KV-HUBHG ALERT hub scratch2 free 37 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 01:24:38 KV-HUBHG ALERT hub scratch2 free 37 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 01:44:38 KV-HUBHG ALERT hub scratch2 free 33 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 02:04:38 KV-HUBHG ALERT hub scratch2 free 38 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 02:24:38 KV-HUBHG ALERT hub scratch2 free 38 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 02:44:38 KV-HUBHG ALERT hub scratch2 free 34 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 03:04:38 KV-HUBHG ALERT hub scratch2 free 33 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 03:24:38 KV-HUBHG ALERT hub scratch2 free 33 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
2026-12-31 03:44:38 KV-HUBHG ALERT hub scratch2 free 33 GB < 45 (EXTRACTED): standing rule triggers v1p6 close 91ce453d9017 stop; lane must act
