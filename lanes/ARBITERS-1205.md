# Race arbiters (COORD decision 2026-12-05 18:54 PST)
Per die the live Claude lane is the arbiter for its Codex counterpart: a Codex result is accepted only after the Claude arbiter reproduces the key numbers with the same inputs (lesson: CODEX2-HEAD East R accepted then withdrawn for stale tap names).
- KV: KV-DIEPLAN (die plan, apply), KV-EA (even tiles), KV-EC, KV-PVROUTE, KV-PVALIGN, KV-RESET, KV-PC-HUB
- S81 leaf: LEAF-VP2 (t74/t53), LEAF-FTSTRIP (t60)
- S81 columns: COL-PLAN2, XTAP2, COL-D2-RESUME
- S81 service/dsdv: SVC2
- S81 serdes: PLATEAU-ECO
- QC: QC-PUB (publish), QC-RESIDUE (SU_C), QC-SEAMS, MDRC-EMPTY (node layout), QC-PG (near-misses)
- HEAD: HEAD-HL8 (split), HEAD-DECKFIX (die deck)
- Count/holds: COUNT-INTEG. Integrity libs: LIB-INTEG (done).
Codex lanes post to CODEX2-<lane>.md; the arbiter lane names the accepted milestone in MILESTONES.md.

## OWNER UPDATE 12-06 (COORD): no reproduction requirement
The owner said Codex results do NOT need a Claude lane to reproduce them. A Codex milestone is accepted as posted. The Claude lane for that die (the arbiter) now CONTINUES the work from the Codex result (takes it through route, sign-off, export, replication) instead of re-measuring it. The real gates stay: signoff.py record, all-layer short scan, merged DRC, the count-integrity checks (COUNT-INTEG), and the estimate/extracted labels (an estimate is never called a result).
