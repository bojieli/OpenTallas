
## DISK-R2 2026-12-01 kw43-wave-1109n/1109 runs cleanup (pass 2, 7-day/INDEX rule)
host | deleted | GB freed | scratch2 free now | skipped: guard / signed-noindex / young
intel1 | 34 | 21.6 | 142 G | 60 / 312 / 1380
epyc9 | 3315 | 444 | 508 G | 3487 / 436 / 1239
epyc10 | 2600 | 1024 | 1.1 T | 3113 / 512 / 1480
epyc8 | 2900 | 852 | 973 G | 3288 / 494 / 1886
epyc2 | 2569 | 610 | 161 G | 3075 / 336 / 726
epyc7 | 2378 | 833 | 1004 G | 2484 / 368 / 1830
Total ~3.8 TB. HBM items and signed-without-INDEX items untouched (list: lanes/SIGNED-NO-INDEX-1201.tsv, RECORDS-R2 holds). Pass 3 (3-day rule for unsigned/NOT SIGNED/SMELL, skip hub-referenced items) running; intel1 done +4.2 GB (1100 skipped as hub-referenced), others in progress. Next: kw45 snapshots, old src_*, finished gate/fork trees.
Proposal (not applied): delete private-kit work dirs 48 h after their signoff is exported or verdict is NOT SIGNED; stop reusing one wave dir for months of plans; auto-retire items with verdict NOT SIGNED older than 3 d.
- 2026-12-01 23:37 PST DONE [DISK-R2] ot-push-main otpush-civil-redfish-984251 on civil-redfish: rc=0 after 60 s, ended 07:36:09, log /home/ubuntu/diskr2/push.log, cmd: ot-push-main 
- 2026-12-02 00:18 PST DONE [DISK-R2] ot-push-main otpush-civil-redfish-2164422 on civil-redfish: rc=0 after 47 s, ended 08:18:27, log /home/ubuntu/diskr2/push2.log, cmd: ot-push-main 

## DISK-R2 2026-12-02 ot-wave-retire (automatic hourly, 7 build hosts)
Merged 2d01cd054fe (rule: private-kit 48 h, unsigned items 72 h, signed+INDEXed 168 h; skips HBM/.keep/signed-without-INDEX/guard/live) and 35103437fd8 (protect only EXACT refs from posts/handoff/private_specs <24 h; census tables and >200-path files do not count). rt/current f43fc1803aa7 carries both. Installed direct via install_wave_retire.sh (user timer ot-wave-retire.timer, hourly) on intel1 epyc2 epyc7 epyc8 epyc9 epyc10 epyc13; log ~/.local/state/ot-wave-retire/log.jsonl.
Automatic runs so far (GB / items) and scratch2 free: intel1 196/120, 314G | epyc2 64/39, 196G | epyc7 444/231, 1.5T | epyc8 488/166, 1.3T | epyc9 237/126, 712G | epyc10 130/89, 822G | epyc13 45/70, 504G.
Earlier manual kw43 passes freed ~3.8 TB (intel1 22 GB, epyc9 444, epyc10 1024, epyc8 852, epyc2 610, epyc7 833).
Not deletable (owner action): signed-without-INDEX items (lanes/SIGNED-NO-INDEX-1201.tsv, RECORDS-R2 keeps); epyc2 QC-RC97V1 11 GB and FLOW-OPS-R3 5 GB hold 39 signed records each not in INDEX; flow-canary, fable-fix-* protected/live.
Open: kw45 snapshots/src_* are handled by the existing hourly ot-retire-superseded; epyc13 is the tightest now (94%).
