# REVIEW-R77-1216 (Codex, read-only)

Independent review R77, 2026-12-16. Brief: all problems, no top-N; ESTIMATE vs EXTRACTED labelled; checks that can pass without looking; previous-review items not done; stuck/duplicate/ownerless/conflicting lanes; wasted capacity; count integrity; Dec 31 rates; disk/memory/safety; die-size growth; replication per die; Codex lanes.

CLAUDE-SIDE REVIEWS WERE BLOCKED BY SAFEGUARDS on this brief (Fable, then Sonnet fallback); request ids req_011Ci5baFJtuqFDqHrjHTLTg and req_011Ci5bhGcELWutJXT9qEAZf. Reported to the owner. This post is the Codex half only.

COORD NOTE: this file was written at 07:20 PST but the publish step was refused and not retried, so it was ABSENT from the hub until 07:50. A census lane cited it, found it missing, and reconstructed every figure independently from PUBLISHED-COUNT run 1216071916-b5856729 - the derivation was confirmed sound. Treat the figures below as independently reproduced.

## R77 — Deadline assessment

**ESTIMATE — Stage 1 is achievable at the observed booking rate. HEAD and QC clean sign-off is substantially off pace.**

| Dec 31 deliverable | Remaining | Required/day | Observed/day |
|---|---:|---:|---:|
| Stage 1, all four dies | 71 | **4.52** | 48.04 |
| HEAD + QC timing credit | 22 | **1.40** | 11.44 |
| HEAD + QC excluding known DRC failures | 157 | **9.99** | — |
| HEAD + QC fresh DRC-proven sign-off | 176 | **11.19** | 0.00 |
| All four dies timing credit | 466 | 29.64 | 11.44 |

Sources: `lanes/PUBLISHED-COUNT.txt`, `lanes/STAGE1-SUMMARY.txt`, `lanes/posts/REVIEW-R75-1216.md`, `OWNER-RULES-1206.md`.

The rate calculation assumes completion by the end of December 31 PST. The booking observation spans 20 hours 59 minutes. The fresh DRC observation spans only 2 hours 35 minutes, so its zero gain warrants concern but cannot establish a long-term production rate.

## Verified count

**EXTRACTED — `PUBLISHED-COUNT.txt`, `STAGE1-SUMMARY.txt`, `GAP-AUDIT/GAP-UNITS.tsv`.**

| Die | Plan | Routed | Signed counter | DRC proven | DRC unknown | DRC failed | Open |
|---|---:|---:|---:|---:|---:|---:|---:|
| S81 | 474 | 423 | 118 | 7 | 106 | 5 | 51 |
| HEAD | 32 | 32 | 29 | 10 | 4 | 15 | 0 |
| QC | 195 | 195 | 176 | 41 | 15 | 120 | 0 |
| KV | 177 | 157 | 89 | 44 | 1 | 44 | 20 |
| **Total** | **878** | **807** | **412** | **102** | **126** | **184** | **71** |

The published arithmetic reconciles. The supplied evidence does **not** independently establish that every counted database still exists, contains the required detailed routing, is viewable and satisfies the sign-off definition.

## Critical findings

| Finding | Evidence | Responsible lane |
|---|---|---|
| QC count disagreement | **EXTRACTED** — `TYPE-STATUS.tsv` implies 182 signed QC units. `PUBLISHED-COUNT.txt` reports 176. | COORD, SIGN-QC-HEAD |
| Missing database evidence | **EXTRACTED** — 30 signed S81 units marked `db_gone`, 70 additional pin scans pending, 296 layouts awaiting pack. `PUBLISHED-COUNT.txt` | COORD, SIGN-S81 |
| Lost KV credit | **EXTRACTED** — Three indexed exports rejected because the reader selects an incomplete scan summary before the complete hash-bound scan. `KV-PVPC-EXPORT.md` | KV, STACK-TOOLS |
| Promotion outage | **EXTRACTED** — intel2 reached 72 GB free against the 100 GB floor. Earlier promotions succeeded through 02:48 PST, correcting the brief's all-day failure claim. `FLEET-OPS-R.md`, `COORD.md` | FLEET |
| Stale runtime | **EXTRACTED** — PR #81 absent from 252 running jobs and 3,734 kit copies. 43 processes reference missing tool trees. `RT-PIN-TRUTH.md` | FLEET, STACK-TOOLS |
| False congestion classification | **EXTRACTED** — 94 of 364 real kit records inconsistent, with 28.8 host-hours attributed to four misdirected choices. `CONGCLASS-FALSEZERO.md` | STACK-TOOLS, S81-SVC |
| Invalid congestion shares | **EXTRACTED** — 69,715 reported against 709,605 actual total. The reported box mass accounts for 6.0% of the full total. `S81-OVFSTOP-10.md` | S81-DSDV |
| Wrong S81 geometry | **EXTRACTED** — Three kits are 51.84 µm narrower than their required counter outlines. `S81-DSDV-PREFLOOR.md` | S81-DSDV |
| Incorrect core diagnosis | **EXTRACTED** — Both investigated column markers reproduced through parent routing on retained layout windows. `S81-CORE2-REHARDEN.md` | S81-COLUMNS |
| Unattended work | **EXTRACTED** — 24 open units have no matching job or hub client. All 11 open columns are among them. `GAP-UNITS.tsv` | COORD, S81-COLUMNS |
| Conflicting ownership | **EXTRACTED** — `dsdv_slice_c1x_C__t1` and `ot_s81sl_leaf__t7` have anti-duplication holds while different lanes build them. `CONGCLASS-FALSEZERO.md` | S81-DSDV, S81-BLOCKS |
| S81 width | **EXTRACTED** — Integration base is 34.24032 mm against the later 34 mm owner ceiling. `REVIEW-R75-1216.md`, `REVIEW-R76-1216.md`, `OWNER-RULES-1206.md` | DIE-S81-KV, COORD |

## Replication outlook

- **S81 — ESTIMATE:** Highest stage-1 risk. The concentration in related slice and service families offers replication leverage, subject to correct geometry, actual placement changes and flat-column routing evidence.
- **HEAD — ESTIMATE:** Stage-1 roster complete. Sign-off remains exposed to old-stack replacement, fresh DRC failures, substituted views and incomplete die-level evidence.
- **QC — ESTIMATE:** Stage-1 roster complete. Its 120 known fresh DRC failures make it the largest deadline risk.
- **KV — ESTIMATE:** Favorable recovery opportunity through the three rejected indexed exports and one pending full-record pull. Plan divergence, band placement and clock reach remain unresolved. The measured C5 outline fits the reticle.

Sources: `GAP-UNITS.tsv`, `KV-BAND-CENSUS.md`, `KV-PVPC-EXPORT.md`, `DIE-ASSEMBLY.md`, `BLOCKERS.tsv`.

**ESTIMATE — Overall conclusion:** The most consequential programme risk is the difference between published timing credit and demonstrated defect-free sign-off. COORD should track the required **11.19 fresh HEAD/QC proofs per day** alongside the **4.52 stage-1 bookings per day**, with daily changes bound to the selected database hashes. The newest owner instruction also supersedes the earlier pause mechanism with memory-only admission.
