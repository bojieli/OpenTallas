# COORD handover note, 28 Dec 16:31 PST (workstation / nearly full)
Published: stage1 765, stage2 344, stage3 11, signed 192 (HBM separate).
Waiting on the user: (a) delete workstation scratch clones + tmp_pack_* ; (b) fix deck V5.M6.AUX.2 / V7.M8.AUX.2; (c) M8 width table in deck looser than manual (exposure being measured).
Build hosts: jobs keep running if the workstation fills. epyc8 ~52 GB, paused (not killed) jobs resume at 65/70 GB via FLEET2.
Deadlines: KV pv_v1n release 19:00 PST 28 Dec; S81 capc5r clock-tap answer 29 Dec 12:00 PST; S81 bound RTL ~18:00 PST.
Lane notes: workstation ~/COORD-work/OPUS-1225/lanes/*.md ; hub ~/coord/lanes/.

## Update 17:16 PST 28 Dec (workstation / at 0 bytes; session transcripts may not be saving)
- Counts: routed 765, timing 307, DRC clean 4, signed 155 (S81 45, HEAD 11, QC 87, KV 12). Full-deck census unfinished (~6-9 h from 16:55): may drop further.
- Waiting on user: (1) disk: delete scratch copies under /tmp/claude-1000/s/119614727096/scratchpad (PVSO 56G, prr, DRC-FIX, lfc, rtg2, sv6, pvrepo, DIE-KV plan copies) OR `sudo tune2fs -m 1 /dev/md0p1`; (2) 50 GB floor for svc_lo t4 (held) / t6 GRT (running epyc7); (3) deck fix V5.M6.AUX.2 / V7.M8.AUX.2; (4) AGIdock read-only to refresh archived_dbs.txt.
- In flight: KV release rel_pv4_strict (epyc7, lane DIE-KV-PV; deadline 19:00); KV pcf chain5 (SF-KV-QKD); KV-SIGN run5/run7; RESIGN-M4 re-signs; DRC-FIX 9 M1 repairs wait for a host; t4/t6 svc_lo netlists stage-count RED (SVC-RTL classifying); S81 capc5r clock-tap answer 29 Dec 12:00.
- Lanes may have lost recent turns: check the host for a running job under your lane name before launching.
- Stopped on purpose: SF-KV-PV a25ceb5b222205588, RD-KV-PV a922e598b43aaa72b (echoing only; resume by SendMessage).
- 17:17: KV pcf method = reroute blocked signal net with temp M4 blockage (supply vias kept). 4 KV/QC items wait only on runs. Nothing new for the user beyond the four questions above.

## 12-28 18:01: workstation / full; almost all lanes DIED (cannot refresh login, ~/.claude disk full). Host jobs keep running unwatched. Do not resume lanes until space is freed. After that: SendMessage each, check host jobs first.

- 12-28 18:34: KV pv4 published (base bdf17402f239, list 68b28e4aa926) but PR-REVIEW OK covered 224d17b8f423 only; re-review requested. DIE-KV-PV lane note could not be written (workstation full).
