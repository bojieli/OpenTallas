# COUNT-AUDIT dry run, kv3_pv_v6 halo arm c5_v6_p14o (12-19; private copy of the live tree incl. the v4e step-[d] write 92fb920b; nothing written)
record bc935afa7651ff1d... db 3c1202c8b6fe74dd... (intel2:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v6_p14o/gen/kv3_pv_v6/stage1/signoff.json, tier ROUTED NOT SIGNED, router DRC 0, nets_wired 437879); modelled in the index as a first export of the name (no INDEX row of kv3_pv_v6 exists).

## Ledger rows naming v6: NONE (EXPORT-HOLD, DIE-BOUND, SWAP-ALLOWED, COUNT-DO-NOT-COUNT, M10-M11-EXCEPTIONS, RECORD-PICK-LEGACY all checked). The only hold is the host file gen/kv3_pv_v6/DO_NOT_COUNT (ARM HOLD 12-18).

## Result
  SIGNED OFF (sign-off counter): 410 (S81 117, HEAD 29, QC 176, KV 88)
  ROUTED, stage 1 (NOT a sign-off number): 830 (S81 433, HEAD 32, QC 195, KV 170)
kv3_pv_v6 | no no   -> yes no bc935afa 3c1202c8 | obligation: - -> -
   kv3_pv_v6 | stage1 no signed no -> stage1 yes signed no | new record / database 3c1202c8b6fe
marks lines only in copy: ['KV\tkv3_pv_v6\tlayout-to-replace\tKV outline change 1080x1520.64 -> 2160x1520.64 (gate C3 plan d4d0f9ec2aab)\tKV-PV\tre-route\treplacement layout ', 'KV\tkv3_pv_v6\trecord-
- COUNT-CHANGES row: kv3_pv_v6 stage1 no -> yes (new record / database 3c1202c8b6fe). routed 829 -> 830 (KV 169 -> 170), signed 410 unchanged. (The copy also shows the v4e swap, already written.)
- marks: layout-to-replace (outline 1080x1520.64 -> 2160x1520.64, gate C3) and record-DRC-rule FAIL: 33 real DRC candidates (class A 1472, class B 0) of 1877 markers, router 0. Marks never change counts; the unit counts at ROUTED, not ROUTED+DRC.
- tier: ROUTED, hash-bound, short scan 0, powered; routed+DRC withheld (the 33).

## Arm choice (COORD two-arm rule: the dry run picks the better arm)
halo arm c5_v6_p14o: DRT 0, shorts 0, PG PASS, STAGE1 ROUTED -> counts. Control c5_v6_p14 (epyc14): DRT 54, shorts 9, STAGE1 NOT-ROUTED -> would not count at all. The halo arm is the better and the only creditable arm. The control must keep its DO_NOT_COUNT and never be enqueued: once v6 is counted, a newer record of the control would WAIT for a SWAP-ALLOWED row (#310 guard), but a first export of the control before the halo arm would be counted first.

## credit_repair plan: not applicable. v6 has no counted record (new unit), so there is no swap row to propose and nothing to lose wires against; the wired-net guard has no base. Recorded figure for the future: nets_wired 437879 (checks.short_scan).

## Ordered steps (no ledger write)
1. KV-PV-REBUILD: remove the DO_NOT_COUNT file c5_v6_p14o/gen/kv3_pv_v6/DO_NOT_COUNT (host file, ot-delete); keep c5_v6_p14 (epyc14) DO_NOT_COUNT.
2. KV-PV-REBUILD: enqueue the record: python3 -I <rt>/tools/autopilot/auto_export.py enqueue <the signoff.json above> --die qwen_kvsys --element kv3_pv_v6 (on intel2). The record carries no auto_export scan:false marker; the host scan could export it too, and #311 does not refuse it (no INDEX row of the name).
3. the drain exports it; the next publish after it is indexed shows exactly one COUNT-CHANGES row (kv3_pv_v6 stage1 no -> yes), routed 830, signed 410, marks layout-to-replace + record-DRC-rule FAIL.
4. count-audit confirms that publish.
