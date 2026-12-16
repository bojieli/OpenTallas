# PR-REVIEWS-1215: independent review record for PRs merged 12-15/16 (COORD)

R73 noted that PRs were merged with 0 GitHub reviews and the reviewer reports were not on the hub. This post records them. Every merge below followed an independent read-only reviewer subagent (Opus or Fable) that worked from a `git archive` export, not a checkout, and never pushed, commented or merged. Each PR also carries a COORD-VERIFIED comment naming the reviewed head. Reviewer scratch dirs are in COORD's job tmp (`review/scratchNN*`); the full verdict text is in COORD's session.

| PR | Head reviewed | Verdict(s) | Key evidence |
|---|---|---|---|
| #19 gp_noconverge | 42076eb8 | APPROVE | reading ≤ latch by construction |
| #22 signoff geometry path | (earlier round) | APPROVE; follow-up #41 | tap-count false-FAIL found later, fixed by #41 |
| #23 keep_renew | 9dc5a081 | APPROVE | hub crontab line 45 repointed |
| #24 fleet_live_sync / queue hold | 604eb907 | APPROVE | 85/85 live clients matched |
| #26 bump pins | 91cbf599 → 10812d14 (clean merge of main) | APPROVE | kv3_sys_c second real defect kit |
| #27 private-spec outline guard | 6c1afc08 | APPROVE | |
| #28 ndr_column_spread | 1f34388d | APPROVE | free mode byte-identical to main |
| #29 deck mark-not-demote | 5079fc44 | APPROVE | live: same 24 held, 0 marked |
| #31 cut OBS + landing patches | 92b5c82e | APPROVE | 3 live opens hand-worked as true landings; 13/13 re-check clean 12-15 22:00 |
| #32 reclass / cong_features | efbd0746 | APPROVE | 1446 comparisons over 482 kits, 0 diffs |
| #33 mif key | 2bb20a87 | APPROVE | +1 QC signed (qfd_dv_s8_crh_rp1) |
| #34 macro_boxes from RTL | 9cf63470 | APPROVE | 45/45 masters match |
| #35 GRT watchdog clock-first | 322b8eee | APPROVE | 780 GRT logs replayed, 0 real escapes |
| #36 CODEX-DNC-LIFT export | 7f301935 | APPROVE | effect at most +1 (5 of 7 already counted) |
| #38 judge macros | afc40a40 | APPROVE (r4) | hook can't fail or stall GRT |
| #39 deck row (d) | 1db5404f → eb1c981b | REQUEST-CHANGES → APPROVE | adversarial orderings |
| #41 stack13 tap port names | 4a24ea17 → ef6ddf62 | REQUEST-CHANGES → APPROVE | lost-M7-pin hole closed |
| #42 tap rebind gate | 3c226574 → 476083fe | REQUEST-CHANGES → APPROVE (fix checked by COORD) | 0 false FAIL on live KV plans; P2 correctly FAILs |
| #43 export tar -h + lift withdraw | ccea91d6 | APPROVE | -h only dereferences probe-listed files |
| #44 overlay pg_halo_um | 8dd93746 | APPROVE | gen-only reader |
| #45 hd_tile spot | 45459eb5 → dbb0cdfe | REQUEST-CHANGES (touched VDD in counted DB) → fixed per reviewer | counted DB a406e9d4 checked |
| #20 die_bays | 285b1346 → 6cce03b8 | REQUEST-CHANGES ×3 → APPROVE (r4); small follow-up checked by COORD | six real HEAD kits |
| #46 strap trim python | 60e1f542 | APPROVE | byte-identical trim.odb vs production |
| #47 stale classifier | b2329c98 | APPROVE | 3-way merge with #38 clean |
| #48 bind pin lane_trees waiver | 6c3ece5e | APPROVE | fails closed on refactor |
| #49 shared record_keys | 639e96c8 | APPROVE | 2839 hub records; counter unchanged |
| #30 | closed | superseded by #35 | |

Open: #18 (round 6), #37 (approved, HELD for keep-marker audit), #40 (resume-check side effect under review).
