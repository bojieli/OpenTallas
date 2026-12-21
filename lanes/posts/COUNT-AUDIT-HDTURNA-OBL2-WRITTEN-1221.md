# COUNT-AUDIT hd_turn_a OBL2 written 12-21 (COORD write now)

DIE-OBLIGATION.tsv base bf167f438564 -> 4d14ea66a142, pushed e27b8013b53e. tally_marks.bound_obligation (rt/current/tools/autopilot) on the NEW row text:

    DRC_FAIL_TEXT in new text: False | string DRC FAIL: count 0 | any DRC FAIL (no colon) count 1
    new db 4a981d6631ad -> bound_obligation startswith: COUNT-AUDIT 12-21: the DRC FAIL mark below described the OLD counted database 1e604561ba5b
       DRC FAIL: in output: False | drc_state: unknown
    old db 1e604561ba5b -> bound_obligation startswith: COUNT-AUDIT 12-21: the DRC FAIL mark below described the OLD counted database 1e604561ba5b
       DRC FAIL: in output: False | drc_state: unknown

Fail-mark pattern is the string "DRC FAIL:" (with colon, matched with in); the new text has 0 of it (one colon-less "DRC FAIL mark" sentence, not matched). Neither db yields a fail mark; the state comes from the judged sweep row (real 0, 13 markers). Expect at next publish: hd_turn_a proven, HEAD+QC proven 74, DRC split 156/1/252.

# s14r/kv3_hub_C reference scan (ends)
Not referenced by INDEX.tsv, SELECTED-DB-*, DIE-OBLIGATION, DIE-BOUND, COUNT-ALIAS, STAGE1-EVIDENCE-*, SIGNED-NO-INDEX, or any record in tier cache / signed-store (0 hits). References are log/snapshot only: SMELL.tsv, TABLE-AUTO/snapshots/CLASS-OWNERS-* (67 snapshots), VIS-QUEUE.tsv, PD-LINT.tsv, and evidence dirs AUTO-CLOSE, CHANNEL-AUDIT, FIX-LEDGER, KV-PV/bindcensus, LAYERS2, RECORDS-HYGIENE, kvhubc-hubC-r1-2160-1216, plus posts CODEX-VISUAL-REVIEW, FLEET-OLDSTACK-JOBS, FLEET-OPS-R, KV-CHANNELS, KV-HUBC. No count ledger depends on the tree.
