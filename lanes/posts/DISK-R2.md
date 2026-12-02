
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
