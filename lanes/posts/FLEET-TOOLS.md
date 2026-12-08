- 2026-12-06 18:58 PST RESULT [FLEET-TOOLS -> COORD] (measured)
  PRIORITY: docker update --cpu-shares=128 (cpu.weight 21 vs 100 default / 1000 crit-die) at 18:29 on 44 stage-2/3 containers (epyc7 2, epyc8 3, epyc9 5, epyc10 6, epyc13 28); watcher pid 1698562 (/srv/opentallas-scratch2/claude/FLEET-TOOLS/stage_shares_watch.sh, 5 min, 12 h) re-applies and restores. Undo per host: rt/current/tools/fleet/ot_stage_shares.py --revert (kill watcher first). Load not reduced: 216-606 on 96 cores at 18:57; priority only reorders CPU.
  SHIM: main 1c83f24bc7c (17 tests), rt/current on hub + 5 hosts 18:39:54. NOT installed (root). COORD install: tools/fleet/ot-heavy-docker (sha256 076ffc4ebaad8fd7) -> /usr/local/lib/ot-heavy/bin/docker on epyc7/8/9/10/13; diff ~/coord/lanes/FLEET-TOOLS-shim-1206.diff (installed has no thread cap; new quota is opt-in OT_HEAVY_THREAD_CAP=1).
  STAGE-1: real wave kit s81_head/hd_mesh_e: autopilot ROUTED 15:49:41, AUTO-EXPORT 15:55 (record faf5d2655a2f); kit_wave q_status ROUTED. Its stage2_auto launch recorded FAILED rc 255 (epyc13 down) and would never retry: fixed main d8413b1461b (not in rt/current at 18:57, was f6c331c752c9). hd_mesh_e record left as is (stage2_timing1206 dir already exists).
  CORE KITS: main run_kit_kv.sh has the stage switch (default stage 1); ECTLK k21/k19 kits written 14:29-14:31 have 0 OT_S1 guards (source commit 60f72ad9aa60 is not on origin); other core generators (hbm, qc legacy, s81 eng/legacy/svc) have no stage switch.
  EARLYOOM (/var/tmp/ot-heavy/exit.log, events since 12-06 16:00 UTC to 02:19 UTC): epyc7 0, epyc8 3, epyc9 5, epyc10 0, epyc13 2 (job-exit records only; journal unreadable without group). IDLE HOSTS: none (vmstat 90-96 % user, 0 % idle at 18:32).
- 2026-12-06 20:26 PST [FLEET-TOOLS watcher] pass 12:
  epyc7 2026-12-07 04:25:34 containers=114 lowered=0 restored=0 held_low=1 apply=True 539.85 
  epyc8 2026-12-07 04:25:57 containers=72 lowered=0 restored=0 held_low=2 apply=True 423.06 
  epyc9 2026-12-07 04:26:21 containers=71 lowered=0 restored=0 held_low=2 apply=True 369.32 
  epyc10 2026-12-07 04:26:35 containers=87 lowered=0 restored=0 held_low=5 apply=True 375.35 
  epyc13 2026-12-07 04:26:45 containers=67 lowered=0 restored=1 held_low=14 apply=True 300.56 
- 2026-12-06 21:40 PST [FLEET-TOOLS watcher] pass 24:
  epyc7 2026-12-07 05:39:26 containers=67 lowered=0 restored=0 held_low=3 apply=True 287.54 
  epyc8 2026-12-07 05:39:31 containers=46 lowered=0 restored=0 held_low=2 apply=True 243.77 
  epyc9 2026-12-07 05:39:42 containers=65 lowered=0 restored=0 held_low=2 apply=True 213.32 
  epyc10 2026-12-07 05:39:58 containers=91 lowered=0 restored=0 held_low=3 apply=True 377.23 
  epyc13 2026-12-07 05:40:04 containers=61 lowered=0 restored=0 held_low=3 apply=True 147.58 
- 2026-12-06 22:51 PST [FLEET-TOOLS watcher] pass 36:
  epyc7 2026-12-07 06:50:49 containers=59 lowered=0 restored=0 held_low=4 raised=0 held_high=13 apply=True 353.11 
  epyc8 2026-12-07 06:51:00 containers=55 lowered=0 restored=0 held_low=1 raised=0 held_high=7 apply=True 310.86 
  epyc9 2026-12-07 06:51:18 containers=87 lowered=0 restored=0 held_low=3 raised=0 held_high=11 apply=True 393.98 
  epyc10 2026-12-07 06:51:32 containers=86 lowered=0 restored=0 held_low=3 raised=4 held_high=22 apply=True 372.20 
  epyc13 2026-12-07 06:51:44 containers=80 lowered=0 restored=0 held_low=2 raised=0 held_high=5 apply=True 442.00 
- 2026-12-07 00:18 PST [FLEET-TOOLS watcher] pass 48:
  epyc7 2026-12-07 08:16:45 containers=91 lowered=0 restored=0 held_low=3 raised=0 held_high=9 apply=True 122.68 
  epyc8 2026-12-07 08:16:50 containers=104 lowered=0 restored=0 held_low=1 raised=0 held_high=10 apply=True 81.21 
  epyc9 2026-12-07 08:17:00 containers=140 lowered=0 restored=0 held_low=2 raised=6 held_high=15 apply=True 102.34 
  epyc10 2026-12-07 08:17:08 containers=89 lowered=0 restored=0 held_low=3 raised=7 held_high=20 apply=True 110.95 
  epyc13 2026-12-07 08:18:08 containers=154 lowered=0 restored=0 held_low=1 raised=54 held_high=94 apply=True 214.56 
- 2026-12-07 02:32 PST [FLEET-TOOLS watcher] pass 12:
  epyc7 2026-12-07 10:32:27 containers=61 lowered=0 restored=0 held_low=2 raised=0 held_high=12 apply=True 200.79 
  epyc8 2026-12-07 10:32:32 containers=48 lowered=0 restored=0 held_low=1 raised=0 held_high=5 apply=True 143.69 
  epyc9 2026-12-07 10:32:39 containers=65 lowered=0 restored=0 held_low=1 raised=0 held_high=8 apply=True 224.18 
  epyc10 2026-12-07 10:32:45 containers=47 lowered=0 restored=0 held_low=2 raised=0 held_high=6 apply=True 185.91 
  epyc13 2026-12-07 10:32:49 containers=35 lowered=0 restored=0 held_low=0 raised=0 held_high=5 apply=True 197.29 
- 2026-12-07 03:38 PST [FLEET-TOOLS watcher] pass 24:
  epyc7 2026-12-07 11:38:37 containers=51 lowered=0 restored=0 held_low=1 raised=0 held_high=9 apply=True 177.34 
  epyc8 2026-12-07 11:38:43 containers=54 lowered=0 restored=0 held_low=3 raised=0 held_high=5 apply=True 141.88 
  epyc9 2026-12-07 11:38:50 containers=53 lowered=0 restored=0 held_low=1 raised=0 held_high=9 apply=True 200.84 
  epyc10 2026-12-07 11:38:53 containers=35 lowered=0 restored=0 held_low=1 raised=0 held_high=3 apply=True 132.90 
  epyc13 2026-12-07 11:38:56 containers=38 lowered=0 restored=0 held_low=0 raised=0 held_high=3 apply=True 175.59 
- 2026-12-07 05:47 PST [FLEET-TOOLS watcher] pass 48:
  epyc7 2026-12-07 13:47:34 containers=40 lowered=0 restored=0 held_low=3 raised=0 held_high=9 apply=True 124.00 
  epyc8 2026-12-07 13:47:41 containers=73 lowered=1 restored=0 held_low=2 raised=0 held_high=5 apply=True 135.67 
  epyc9 2026-12-07 13:47:44 containers=40 lowered=0 restored=0 held_low=1 raised=0 held_high=7 apply=True 117.60 
  epyc10 2026-12-07 13:47:49 containers=43 lowered=0 restored=0 held_low=1 raised=0 held_high=5 apply=True 96.54 
  epyc13 2026-12-07 13:47:52 containers=43 lowered=0 restored=0 held_low=1 raised=0 held_high=4 apply=True 111.78 
- 2026-12-07 06:51 PST [FLEET-TOOLS watcher] pass 60:
  epyc7 2026-12-07 14:51:44 containers=28 lowered=0 restored=0 held_low=0 raised=1 held_high=10 apply=True 98.07 
  epyc8 2026-12-07 14:51:48 containers=65 lowered=0 restored=0 held_low=2 raised=0 held_high=6 apply=True 113.57 
  epyc9 2026-12-07 14:51:51 containers=34 lowered=0 restored=0 held_low=0 raised=0 held_high=6 apply=True 117.28 
  epyc10 2026-12-07 14:51:54 containers=48 lowered=0 restored=0 held_low=1 raised=0 held_high=4 apply=True 73.60 
  epyc13 2026-12-07 14:51:56 containers=37 lowered=0 restored=0 held_low=1 raised=0 held_high=6 apply=True 88.01 
- 2026-12-07 07:55 PST [FLEET-TOOLS watcher] pass 72:
  epyc7 2026-12-07 15:54:55 containers=34 lowered=0 restored=0 held_low=0 raised=0 held_high=3 apply=True 81.42 
  epyc8 2026-12-07 15:54:58 containers=40 lowered=0 restored=0 held_low=1 raised=0 held_high=6 apply=True 88.94 
  epyc9 2026-12-07 15:55:01 containers=49 lowered=0 restored=0 held_low=0 raised=0 held_high=2 apply=True 74.25 
  epyc10 2026-12-07 15:55:05 containers=54 lowered=0 restored=0 held_low=1 raised=0 held_high=3 apply=True 91.78 
  epyc13 2026-12-07 15:55:08 containers=28 lowered=0 restored=0 held_low=0 raised=0 held_high=5 apply=True 121.95 
- 2026-12-07 09:11 PST [FLEET-TOOLS watcher] pass 84:
  epyc7 2026-12-07 17:10:44 containers=35 lowered=0 restored=0 held_low=0 raised=0 held_high=4 apply=True 118.48 
  epyc8 2026-12-07 17:10:51 containers=56 lowered=0 restored=0 held_low=3 raised=0 held_high=6 apply=True 184.27 
  epyc9 2026-12-07 17:10:55 containers=44 lowered=0 restored=0 held_low=0 raised=0 held_high=2 apply=True 124.54 
  epyc10 2026-12-07 17:11:03 containers=49 lowered=1 restored=0 held_low=2 raised=0 held_high=3 apply=True 138.77 
  epyc13 2026-12-07 17:11:46 containers=20 lowered=0 restored=0 held_low=0 raised=0 held_high=2 apply=True 94.94 
- 2026-12-07 10:20 PST [FLEET-TOOLS watcher] pass 96:
  epyc7 2026-12-07 18:19:39 containers=44 lowered=0 restored=0 held_low=0 raised=1 held_high=16 apply=True 201.15 
  epyc8 2026-12-07 18:19:48 containers=74 lowered=0 restored=0 held_low=1 raised=3 held_high=11 apply=True 203.91 
  epyc9 2026-12-07 18:19:53 containers=41 lowered=0 restored=0 held_low=0 raised=0 held_high=13 apply=True 140.13 
  epyc10 2026-12-07 18:20:01 containers=53 lowered=1 restored=0 held_low=4 raised=1 held_high=15 apply=True 210.66 
  epyc13 2026-12-07 18:20:03 containers=23 lowered=0 restored=0 held_low=0 raised=0 held_high=2 apply=True 77.22 
- 2026-12-07 11:25 PST [FLEET-TOOLS watcher] pass 108:
  epyc7 2026-12-07 19:25:14 containers=43 lowered=0 restored=0 held_low=0 raised=0 held_high=16 apply=True 201.91 
  epyc8 2026-12-07 19:25:23 containers=76 lowered=0 restored=0 held_low=1 raised=0 held_high=15 apply=True 144.86 
  epyc9 2026-12-07 19:25:28 containers=35 lowered=0 restored=0 held_low=0 raised=0 held_high=14 apply=True 148.42 
  epyc10 2026-12-07 19:25:35 containers=51 lowered=2 restored=0 held_low=3 raised=1 held_high=18 apply=True 209.42 
  epyc13 2026-12-07 19:25:37 containers=30 lowered=0 restored=0 held_low=2 raised=0 held_high=2 apply=True 66.16 
- 2026-12-07 12:31 PST [FLEET-TOOLS watcher] pass 120:
  epyc7 2026-12-07 20:30:52 containers=40 lowered=0 restored=0 held_low=0 raised=0 held_high=17 apply=True 196.36 
  epyc8 2026-12-07 20:31:02 containers=65 lowered=0 restored=0 held_low=1 raised=0 held_high=14 apply=True 251.45 
  epyc9 2026-12-07 20:31:07 containers=36 lowered=0 restored=0 held_low=0 raised=0 held_high=17 apply=True 202.04 
  epyc10 2026-12-07 20:31:14 containers=55 lowered=0 restored=0 held_low=1 raised=0 held_high=20 apply=True 209.98 
  epyc13 2026-12-07 20:31:19 containers=28 lowered=0 restored=0 held_low=0 raised=0 held_high=8 apply=True 130.43 
- 2026-12-07 13:25 PST [FLEET-TOOLS watcher] ended after 12 h
