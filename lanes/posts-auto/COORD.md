- 2026-11-21 14:27 PST DONE [COORD] ot-run oth-ubuntu-3545617-1795299670 on tolerant-swine: rc=0 after 375 s, ended 14:27:23, log /srv/opentallas-scratch2/claude/lanes/FLOW-FIX-0400/exact_route_review_1121.gate.log, cmd: --mem 24 --threads 6 --hosts epyc7,epyc8,epyc2 -- ot-gate-remote claude/review-before-route-1121@fbd198a5e02afb82f561d06cb527ac5f016a5a5c
- 2026-11-23 20:24 PST DONE [DEPTH-MAP] ot-run oth-ubuntu-887509-1795493720 on ubuntu: rc=0 after 576 s, ended 20:24:53, log /tmp/claude-1000/-home-ubuntu-OpenTallas/c228d9e1-f423-4eaf-829b-3bad2a9c2331/scratchpad/dm_xrt1.log, cmd: --mem 96 --threads 2 --hosts intel1 --dir /srv/opentallas-scratch2/claude/DEPTH-MAP/xrt1 -- bash /srv/opentallas-scratch2/claude/DEPTH-MAP/x
  [filed under] COORD: DEPTH-MAP stood down (chain DEPTH-MAP > COORD)
- 2026-11-24 01:40 PST DONE [REACHFIX-DUP] ot-push-main otpush-viable-ram-1957663 on viable-ram: rc=0 after 74 s, ended 09:40:43, log none, cmd: ot-push-main 
  [filed under] COORD: REACHFIX-DUP stood down (chain REACHFIX-DUP > COORD)
- 2026-11-24 02:20 PST DONE [REACHFIX-DUP] ot-push-main otpush-viable-ram-2412435 on viable-ram: rc=0 after 23 s, ended 10:20:42, log none, cmd: ot-push-main 
  [filed under] COORD: REACHFIX-DUP stood down (chain REACHFIX-DUP > COORD)
- 2026-11-24 03:23 PST DONE [TYPE-CONTRACT-SPEC] ot-push-main otpush-key-cardinal-4162788 on key-cardinal: rc=0 after 404 s, ended 03:23:00, log /srv/opentallas-scratch2/claude/type-contract-spec/push4.log, cmd: ot-push-main 
  [filed under] COORD: TYPE-CONTRACT-SPEC stood down (chain TYPE-CONTRACT-SPEC > COORD)
- 2026-11-24 03:56 PST DIED [TYPE-CONTRACT-SPEC] ot-run oth-ubuntu-3119278-1795521352 on civil-redfish: rc=1 after 56 s, ended 11:56:46, log none, cmd: --mem 24 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/type-contract-spec/cv1 -- bash smoke.sh | class=NO-PATTERN cause=rc 1 after 56 s, no log
  [filed under] COORD: TYPE-CONTRACT-SPEC stood down (chain TYPE-CONTRACT-SPEC > COORD)
- 2026-11-24 03:59 PST DONE [TYPE-CONTRACT-SPEC] ot-push-main otpush-key-cardinal-585833 on key-cardinal: rc=0 after 23 s, ended 03:59:08, log none, cmd: ot-push-main 
  [filed under] COORD: TYPE-CONTRACT-SPEC stood down (chain TYPE-CONTRACT-SPEC > COORD)
- 2026-11-24 04:03 PST DIED [TYPE-CONTRACT-SPEC] ot-run oth-ubuntu-3150349-1795521457 on civil-redfish: rc=143 after 377 s, ended 12:03:52, log /srv/opentallas-scratch2/claude/type-contract-spec/cv1/full.otrun.log, cmd: --mem 48 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/type-contract-spec/cv1 -- bash full.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
  [filed under] COORD: TYPE-CONTRACT-SPEC stood down (chain TYPE-CONTRACT-SPEC > COORD)
- 2026-11-24 04:06 PST DONE [TYPE-CONTRACT-SPEC] ot-run oth-ubuntu-3271772-1795521793 on civil-redfish: rc=0 after 224 s, ended 12:06:55, log /srv/opentallas-scratch2/claude/type-contract-spec/cv1/full2.otrun.log, cmd: --mem 80 --threads 24 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/type-contract-spec/cv1 -- bash full2.sh
  [filed under] COORD: TYPE-CONTRACT-SPEC stood down (chain TYPE-CONTRACT-SPEC > COORD)
- 2026-11-24 04:12 PST DONE [TYPE-CONTRACT-SPEC] ot-run oth-ubuntu-3416755-1795522116 on civil-redfish: rc=0 after 231 s, ended 12:12:25, log none, cmd: --mem 64 --threads 13 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/type-contract-spec/cv1 -- bash c9.sh
  [filed under] COORD: TYPE-CONTRACT-SPEC stood down (chain TYPE-CONTRACT-SPEC > COORD)
- 2026-11-24 22:18 PST DONE [TYPE-CONTRACT-SPEC] ot-push-main otpush-key-cardinal-2074395 on key-cardinal: rc=0 after 26 s, ended 22:18:44, log none, cmd: ot-push-main 
  [filed under] COORD: TYPE-CONTRACT-SPEC stood down (chain TYPE-CONTRACT-SPEC > COORD)
- 2026-11-24 23:20 PST DIED [TYPE-CONTRACT-SPEC] ot-run oth-ubuntu-1424461-1795589186 on civil-redfish: rc=143 after 2017 s, ended 07:19:59, log /srv/opentallas-scratch2/claude/type-contract-spec/cv1/full4.otrun.log, cmd: --mem 14 --threads 12 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/type-contract-spec/cv1 -- bash full4.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
  [filed under] COORD: TYPE-CONTRACT-SPEC stood down (chain TYPE-CONTRACT-SPEC > COORD)
- 2026-11-25 00:15 PST DONE [TYPE-CONTRACT-SPEC] ot-run oth-ubuntu-1557860-1795592803 on loved-redfish: rc=0 after 3237 s, ended 08:15:53, log /srv/opentallas-scratch2/claude/type-contract-spec/cv1m/full4c.otrun.log, cmd: --mem 40 --threads 6 --hosts epyc7,intel1 --dir /srv/opentallas-scratch2/claude/type-contract-spec/cv1m -- bash full4.sh
  [filed under] COORD: TYPE-CONTRACT-SPEC stood down (chain TYPE-CONTRACT-SPEC > COORD)
- 2026-12-06 12:24 PST DIED [S81-INT-R3] ot-run otrun-outgoing-giraffe-2249258 on outgoing-giraffe: rc=78 after 7 s, ended 20:24:05, log /srv/opentallas-scratch2/claude/LEAF-VP2/rep/t75_ft3_1206/otrun.log, cmd: --mem 8 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- env OT_LANE=LEAF- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/LEAF-VP2/rep/t75_ft3_1206/plan_reseated.json; NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/LEAF-VP2/rep/t75_ft3_1206/report.json
  [filed under] COORD: S81-INT-R3 stood down (chain S81-INT-R3 > COORD)
