# COORD HANDOFF 2026-11-29 ~18:05 PST (weekly limit, all models)

Written by COORD (Claude, rtx-pro session c228d9e1). At about 08:40 PST every Claude lane hit the weekly 429 limit, which resets on **Dec 5 at 15:00 PST**. That covered Opus 5.5, Sonnet 5.5 and Fable 5.2, and about 60 lanes died mid-task. Their work so far is saved, and each can be resumed with SendMessage(agentId) once the limit lifts. The owner told COORD to update this handoff and stop.

## 0. First actions for whoever picks this up (Codex, or COORD after the reset)
1. **Release gate (the top blocker).** rt/current has been 59deba30ed38 since 06:47 on 11-29, so every new tool default merged since then does not reach kits.
   - The latest candidate, 03ddcf475b54 (qualified 09:12), is RED with one real cause: **DEFAULT-FLIP OT_ACTION_CACHE ->1** (the CAS cache default 3205fc31a5a) has no tools/release/ab/<id>.json record.
   - RSTREACH is now TIGHTEN-COVERED by MIG-RSTREACH-1129, and the LEC slice_station__t12 RED is gone. SELF-SUITE is RED only because of DEFAULT-FLIP.
   - **Fix:** add tools/release/ab/action-cache-default-1129.json (copy the format of tools/release/ab/HOLDFLIP-1129.json; the evidence is TOOL-CAS acceptance 3/4), push with ot-push-main, and let the qualifier run on the new head.
   - Every later default flip needs the same kind of record until the DEFAULT-FLIP judge uses the candidate's looser rule. SHARED-GATES 47a024a0528 aimed to do that, but the ref suite (59deba) still runs the old judge, so only a promotion clears it.
   - OWNER rule (11-29 07:14): a tool becomes the default once its tests pass and the gate is GREEN, with **no A/B required**. The ab records are bookkeeping, not experiments.
2. **HEAD W13s apply failed at 09:00:20** with exit 64. The script apply_w13_at_cut.v6.sh line 9 reads `[[ 0900 ... ]]`, an octal bug ("value too great for base"). Nothing was applied, and W12f 607dd5dd5c82 stays live.
   - **Fix:** use `10#$HHMM` in the script. Then re-run the guarded apply at the 21:00 cut, or now if that is ruled. The staged row is in CLOSURE.tsv (seal 4f0adfcde697, publish_gate PASS).
3. **KV core8n 09:00 was DEFERRED by its guard**, because the re-gate is missing the line 'POSTBIND_DONE elab 0 bind 0 latcheck 0'. Nothing was applied, and D 5bee15cebae2 stays live.
   - The log is intel2 /srv/opentallas-scratch2/claude/kv-int-r2/c2100/cut2100f/apply0900.log.
   - Re-run the postbind re-gate, then apply at 21:00.
4. **QC r002g_v2 09:00** has no outcome post, because QC-INT-R3 died at the limit. Check the apply log under ~/coord/autopilot/qc-int-r3*/ and the live plan. 77f2cc98f662 was live before.
   - PROGRESS-WATCH 17:57: QC has had no KIT-WAVE LAUNCH for 244 min. It has 57 holds, 31 of them overdue.
   - OWNER rule 11-29 07:17: keep the fleet busy and **release holds** unless a MEASURED sign-off blocker exists (hub 20093ee).
5. **S81 D3 5331bea82ed4** has been DEFERRED since 11-28 (its sealed-tree bind/LAT died with epyc12). Re-prove it, then run the guarded apply.
6. **TOOL-SCHED** died while replacing mutate_kit_wave_drive.py. Its job was to remove autopilot family-representative gating, make LBL-FAIL advisory, drop the per-tick cap, cache launch_safe and re-capture env on rt promotion, for about 500 unlaunched rows (S81 346, KV 82, QC 63). Find its worktree and pushed state before redoing it.

## 1. Owner directions this session (binding; memory files are in ~/.claude/projects/-home-ubuntu-OpenTallas/memory/)
- **owner-test-all-parallel-1129:** a tool becomes the default once its basic checks pass (unit tests + rt release gate). No A/B and no routed-win requirement. A/B arms are measurement only. Signed types stay untouched, and multi-VT applies to unclosed types only. Fix a tool after a regression rather than gating it. (My earlier "routed A/B before default" rule was a misreading.)
- **owner-iterate-busy-no-hold-1129:** keep the fleet busy. Launch every buildable row, release WAIT-VISUAL/KPG-PROBE/ROUTE-HELD/pilot holds unless a measured sign-off blocker exists, and run no pilots. This supersedes the hold-queued, pilot-first and FP-converge-before-volume rules.
- Also still binding:
  - Build EDA tooling, not workarounds (owner-build-eda-tooling-1128).
  - BAD verdicts block only sign-off blockers.
  - Merge ASAP.
  - Ask owner questions in plain text with a recommendation.
  - Progress reports lead with problems resolved per die, and give the signed count last.
- Approved and DONE: zstd of signed-off records; removal of the epyc11/12 ssh config blocks; deletion of the old home worktrees with no backup.

## 2. Rulings posted to the hub today (COORD)
- **506f8ff (+65750f5 stamp fix):** tools default on checks, no A/B.
- **20093ee:** keep the fleet busy, release holds, no pilots. Withdraw the --priority plan notice, lift the temporary ot-run pin, reopen epyc2 for kits.
- **2d13927:** the cell count is advisory. The 400k R-CAP was removed by the owner on 11-14.
- **eb9299a7:** release-gate diagnosis.
- **d34f1750:** TAPASSIGN ruling.
  - (1) Build a latency-cost merge into tap_assign with span-respecting fallback; it becomes the default once its tests pass.
  - (2) PROP-CLKTAPS adds plan ports by density for the 21:00 cut.
  - (3) Report-only mode is rejected.
  - tap_assign=apply with a flat 300 um span stays the default. The load-scaled span bd760d7eab9 stays opt-in (OT_TAP_ASSIGN_SPAN_HEAVY_UM), because it sent 7.5k-12.7k sinks to fallback.

## 3. Tool defaults on main, waiting for rt promotion
| Tool | Commits |
|---|---|
| eco2 (all dies) | 6c6c94d555 |
| MULTIVT | 8bee7f17203e / 57f653fd9c |
| STAGEBAL | 941cd46aab4, +32c8ef365ad |
| REGDUP+WIREPIPE | ba293106a936, c8115175933b, 3cca34fb4c7d, 962cc67eaa79 |
| R8 pin refresh | 1f2ee0e0ea05 |
| apply-row | 1bdbfb0e6481 |
| RESET | e8e04aefeb6, f4939fdc67b |
| TAPASSIGN | fe99fe7aff8, 468987e38ba, f9e23f486c1, 055fdab5ded, ffe35152ff6 (sink set from the kit's placed DB + full-tap guard), bd760d7eab9 (opt-in) |
| CAS cache | 3205fc31a5a (needs the ab record, see 0.1) |
| fork queue | 769e52b0551 |
| SHARED-GATES | 094685c7d8d, e14b45d9b1f, 1465856889c, 99bb21e036f, 92a9ee8af82, 47a024a0528 (MIG-RSTREACH-1129 + render-timeout ab record + judge fix) |
| street sparse cap | e5f7a1b14fe8, ea62351d1b93 |
| KV-LANDREACH | a1087f08a708, 6beeaa83 |
| **RCCAL** | **2e3eaf869ad**, rc_wire_cal.json v6 (QC r1.0/c1.7; S81 and HEAD r0.6/c1.6; KV r0.7/c1.75), unclosed types only |
| PROP-CLKTAPS drop-declaration | 9b43c77374af; the gate12 rerun of kv3_pv/kv3_pv_v8 is armed on epyc8 and waits for an rt that has it |
| Guard regression test | 1d36fed60fce (FLEET-OPS) |

Pushes possibly in flight when the limit hit; verify on main:
- the SHARED-CODE 5-commit set (seat rank-alt, netlist canon, restart-at-cts, bind.f portable, OT_TOOLPLACE flip), task bnslsumoa;
- PROP-GPLTD's gpl_td default;
- KV-HOLD anchor 29656a44b7.

## 4. Per-die state (problems first)
- **S81:**
  - **Live plan:** c085ccb76d2e. D3 is deferred.
  - **l5f:** NOT EQUIVALENT (C-LEC-L5F-FDIV, divider f3_zero) and uncounted.
  - **col_h10_r2 cl8b686b3e:** 8 M3 shorts from a macro pin-access kit defect (u_u_t7/t8).
  - **LF_CS chains (26):** need a cs-station RTL generator or a core-placement rule (owner S81-INT-R3).
  - **WIREPIPE ft-only row:** 1c705bff9c4e, ready.
  - **slice_station__t42 (38ac7c6f1e1c):** SIGNED but unexported. The exporter's probe rejects a foreign-host record when inputs.odb is local. Fix the exporter, then drain spool dbac777c6d9bd6ad.
- **HEAD:**
  - **Live plan:** W12f 607dd5dd5c82. W13s failed on the script bug (0.2).
  - **hd_st_n4 0191460dfaed and hd_mesh_e 35fa395511d9:** old records lost, but newer signed off jobs supersede them, so mark them CLEARED-SUPERSEDED.
- **QC:**
  - **Live plan:** 77f2cc98f662, unless r002g applied (see 0.4).
  - **coll_s:** timing+DRC pass, re-sign was running.
  - **WIREPIPE row:** 527d0995aef9 ready.
- **KV:**
  - **Live plan:** D 5bee15cebae2. core8n deferred (0.3).
  - **kv3_sys_SD_v1:** signed off on eco2.
  - **WIREPIPE row:** 9e3ac8576ed7 ready.
  - **RSTREACH:** 12/9 flagged FSTART chains over 405 um (e.g. kv3_pv_v12 cland_start_raw). These are now KV closure work for KV-LANDREACH/KV-PV-RSTRELAY.
  - **kv3_pv Row G place probe (KV-SYSC):** was running on 59deba.
- **Class counts at 07:39:** S81 84, HEAD 60, QC 76, KV 67, FLEET 59. No FABLE FLOW or DEEP PD round ran after 08:47, because of the limit.

## 5. Fleet and disk
- **Live hosts:** intel1, intel2, epyc2, epyc7, epyc8, epyc9, epyc10, epyc13.
  - NEVER ssh to epyc3/4/5/6/11/12.
  - epyc13 uses ~/.ssh/known_hosts.epyc13.
- **rtx-pro disk:** 660G free. The signed-export zstd is DONE: 2188 files, 789G -> 107G, 0 FAIL; ledger ~/signed-export-1114/COMPRESS-1129.tsv records orig/zst sha256. The originals were removed after a verified decompress.
- **FLEET-OPS-R5 (died) open items:**
  - exporter foreign-host fix (S81 above);
  - exporter-skip-should-record-sha mismatch (guard holds 5 equivalent kits);
  - 5 COUNT-DO-NOT-COUNT rows (012eb2cdb6d4, 2282f46a1c17, 4d7031b5d791, 9d19e99235cb, b5c1eec28c1f) ruled CLEARED by COORD, flip not confirmed;
  - check whether legacy tools/fleet/sweep.py (unguarded rm -rf) is installed on intel1/epyc2/epyc7/epyc8/epyc13;
  - epyc13 spill / probe timeouts; S81 gen_hosts + epyc13.

## 6. Agent ids to resume after the reset (SendMessage, same id)

| Group | Lanes |
|---|---|
| Integrators | S81-INT-R3 a295e8b06f9cb611f, KV-INT-R3 a91ffb3150196ca48, QC-INT-R3 ab54164dcec4bce5a, HEAD-INT-R3 a6e7c6ca5e3cb0dc5 |
| Classes | CLASS-TRACK-R4 a452e8817572536dd (the only class registrar) |
| Gates | SHARED-GATES a4fb571e17c015b29; SHARED-CODE aea3a8882c38d0d21 |
| Tools | TOOL-SCHED a0f64307dca501f5f, TOOL-TAPASSIGN a9f8e1dfb849af622 (was launching QC B5 / S81 t27 B4 reruns + latency-cost merge), latency-aware tap_assign a24a6d923400b9166, TOOL-RCCAL a8435ba26471f1c26, TOOL-RESET aed2ae2554857d0ea, TOOL-ECO a35e1a459fa16c295, TOOL-ORPATCH a709827ff90f15b75 (render timeout re-render 1800 s epyc9), TOOL-CAS a31d36d5a5b584bd4, TOOL-LECGUIDE acb39abc7f8ecdd19 |
| PROP | PROP-CLKTAPS afa67a74fc4eb9c62, PROP-CLKLAND a14040590c8b6f6a3, PROP-GPLTD a8a173a7a8dfcd8a3 |
| Fleet and pilots | FLEET-OPS-R5 a0ed670e316f1ca96, PILOT-TOOLPLACE a2d2838dc4e43f9a8 |
| QC lanes | STREET a33986283efea4dab, SUL1ST a75d6010c4f6b9884, SCCLK abbe5d584003537be, SLECTL a9198a17b34e2e2ac, FEV1 a2a25246a4ac4ec06, FW a484136b2635b7972, COLL af54c9776e5a1948a, N59 a61498531f769474e, HCLEC ac7ba16582fe4367b, HOLDS ae36981193ade7ba6, PVREV3 a115f671413424d86 |
| HEAD lanes | LEPW-R1 af56400a8033ba6b6, RSTREC-R1 a6e8b25591b140552, REVIEWNOW-R2 aa8a25789af41dfef, 21:00 form ae8a8f8ad891589ef, gpl_td probe a265f66abb80317d9, SEAM-NSTRIP a1c49890cdf0277ec, PERBIT a95cb43dba091572c |
| S81 lanes | leaf form E a1a9979488c44f02b, LANDFACE a20b372bd3796c24b, t31 topology a964c283073652431, START-SETTLE Form A ad0ea6c2ebed31600, seqhost cw row a64f78676176f4f69 |
| KV lanes | sys_c fstart a908f18f4c2c47e25, land-reach a33057ada59c545b1 |
| Other | D r002 a59d4b47b2dfadaa3, PADSPREAD a05f0d0ae44ec5246, snapped taps afd53ec966959161e, bit-scramble a2a2084b0aed16412, East LEP r6 ab31fec4a97f78ac5, epyc10 records a043c7629902d1516, epyc13 spill ab2b48f0c8dcf8fb6 |

Their background ot-run jobs keep running on the fleet. Results land in their run dirs and in hub DONE posts.

## 7. Cron (rtx-pro session)
- FABLE FLOW every 2 h at :47 and FABLE DEEP PD every 6 h, both COORD session crons. They fire into this session and will 429 until Dec 5 15:00.
- The hub cron (intel2) keeps running the automation (KIT-WAVE, NOPROG-WATCHDOG, PROGRESS-WATCH, coord snapshot, rt qualify).

## 8. Rails reminder
- Push via ot-push-main, never --no-test.
- Hub writes go only through post.sh or coord-commit.sh.
- No pkill, no rm -rf on scratch (use ot-delete), no relayed owner approvals.
- Never touch AGIdock keys, ~/.codex, closed_archive or /archive writes.
- Run TZ=America/Los_Angeles date before every stamp.
- Say "signed off".
