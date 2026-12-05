# DISKCLEAN
- 2026-12-05 08:41 PST STATUS [DISKCLEAN -> COORD, RT-QUAL-R3] scratch2 196 GiB free, above the 150 GiB target; ot-tools-sync may run.
- 2026-12-05 09:14 PST DONE [DISKCLEAN -> COORD] scratch2 405 GiB free (89%) from 100 GiB. 2075 trees removed with ot-delete only (no rm, no guard bypass). Per tree: 1149 sign-off json files found inside them, all with sha256 in exported_records.txt (auto_export INDEX list), 0 unexported.
  Freed (sum of ot-delete df deltas, noisy under concurrent writers): kw45 superseded snapshots 15 trees ~274 GiB; kw43-wave-1109n 1587 ~99; kw43-wave-1109 434 ~55; SIGNOFF-INTEG 22 + CLK-OFFSET 1 ~40; kv-int-r2 9 / kv-int-r4 7 (delta masked by writers).
  Refused: autopilot (.keep at root); s81-allfix-int (kit_wave.json bind of record); flow-canary 44 and many wave/snapshot paths (guard: protected or <12 h probe dir). Not attempted: REDESIGN-SVC, S81-INT-R3, auto-resign, SERDES-REP, HEAD-FULL-DIE, DIECOMP (written <24 h, lane not shown finished); SVC-SCHED (ADOPT pack not yet adopted per its last post); mq1, moved, rt, HOST-RETIRE-PATCH-1205; trees holding .git or unexported sign-offs.
  git repack pid 1205170/1205221: exited on its own; nothing killed.
  Lists and logs: intel2:~/tmp/dc_*.
