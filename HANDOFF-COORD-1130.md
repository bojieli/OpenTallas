# HANDOFF-COORD-1130 (Claude COORD -> Codex), 11-30 ~03:15 PST

Claude stopped all lanes at the owner's request (token budget). No Claude agent is running. Jobs launched on the fleet (ot-run/systemd) keep running; nothing was cancelled by the stop.
Owner rules: memory index in rtx-pro ~/.claude/projects/-home-ubuntu-OpenTallas/memory/MEMORY.md (newest entries at the bottom are binding). Hub = intel2 ~/coord (local ~/coord is stale).

## Binding owner decisions from 11-29 evening / 11-30 night
- Counting: signed off = routed + exported viewable (web explorer) + TT setup >= -42 ps, FF internal hold >= 0, DRC 0 + no known defect. Port hold/parent check, probe-through, unproven LEC are metadata only.
- NEW 11-30 ~00:20: blocks containing macros also need a passing merged-GDS (full layout) DRC to count; sweep already-counted ones and hold failures (mark-only).
- Plan check slim: block only on generation/strict bind, G0, latency, netlist; apply each die change AS SOON AS it passes (no 09:00/21:00 wait). publish_apply now refuses a blocking gate failure (04e4c19f6c).
- Tool defaults with measured harm OFF; per-type blocker list (lanes/TYPE-STATUS.tsv) instead of class counts. New default needs TOOL-AB on/off verdict (blocks only the push that turns a tool on).
- Reviews: no 2-h flow review; 6-hourly Fable deep review reports only blockers of named unsigned types. (Claude's cron for it is deleted; restart it if wanted.)
- HBM stays parked. Push count: launch unblocked types, apply fixes at once, relaunch stale results, finish running builds, close near misses.
- Sonnet for execution, Fable for planning/review, no Opus.

## Counts (hub SIGN-RATE, ~00:09): any plan 629, current plan 490. Explorer: 629/629 have layout.

## Releases
- rt/current = d8c502953ec9 (02:28), includes: tool-placement seat release OFF (9d2e8af085), S81 pre-CTS clock latency fix (f4b01c2413f), wire-RC cal + fix (7e75+77595), GRT single-pass residual (2ff6de28), watchdog fix (27adc1f292), REGCAP check (84ea9e6306), QC no_latch tool (451dbd7019a + schema 5c5d5c154c1), KV dly_spread detour fix (c1fcc89dcd0), gate speedup (4fbb101ae7, 04e4c19f6c), KV hop-latch strip CTS crash fix (72f7612f87d9), resume-env fix (d8e7cdbee45). OT_KEY_RESOLVE is opt-in (set OT_KEY_RESOLVE=1 in item_env where needed).
- On main, not yet confirmed in rt: rst_tree chain move 04c14d6ed339 (KV pv_v1n), view EOL PG check b245db59dd, routecut check 2cf4ff07595, archive index fix 937bf74a62. Promotions paused 05:30-09:10.

## URGENT owner items (unanswered)
1. AGIdock /archive FULL since ~22:55 11-29 (14764 GB, 0 free). 17 signed records waiting; full copies verified on rtx-pro. Recommendation: grow the volume (~500 GB needed); else review opentallas-signed-1106 (4260 GB, no verified second copy). Never write/delete on the archive without the owner. After space: re-queue failed exports (retries exhausted).
2. epyc7 scratch2 at ~224 GB free: moving l0-fixtures (510 G, .keep, DeepSeek checkpoint) to epyc13 needs owner yes.
3. KV auto placement reviewer (auto_visual_review_skip []) offered, no answer; KV-PLACEREV lane was reviewing by hand (now stopped) -> KV placements will sit ROUTE-HELD until reviewed.
4. Cancel the KV 22:45 wave kits carrying harmful defaults (offered, no answer). Evidence: kv3_sys_c -7432 ps in wave vs -12 ps clean.
5. KV pc position-ID legs as false paths after a constants proof: COORD allowed as follow-up; owner may override.

## Key open technical items by die
S81 (unsigned ~350 rows):
- sstn_base566 view 99e0e97e/564bcdbc has stale M5 PG ports -> real merged-GDS shorts (1215 vs 0 on new view 53ac564401c2/091bcfe9944d). All col rows (216) need the repoint (formG, freeze was 02:30 - check whether formG sealed/applied) and rebuild from floorplan. Col kits still running on old view are unsignable (pv047ea3b3, pv799da6f8, pv0bdbc3f3, pv0c1de895) - cancel. 6 counted col_h10/h9_r2 records held (any-plan -6). dsfd_qbank_N and ot_s81_cfg7_seq views also have false PG ports (unowned).
- Column macro-pin repoint row 9afad06fa1ba; xrt view row 94aeec728092; leaf view fix 05da519 (t27 proof r27g on epyc7 BLK-S81-VIEWEOL, read DRT EOL count, was ~460).
- Leaf one-flop broadcasts 1-2 mm (80 rows), col_h9_r0 671 um hop (60), serdes rc[0] (11), dsdv west density: lanes were being started (aa8d8fb69bc1d3262 leaf broadcast, a01228f6cb4df8024 dsdv, a2ac7eeea4aac80bc serdes) - all stopped mid-way.
- col_h10_r1 8 relaunch keys added (kit_wave ea2b97dc5c0) but held for the sstn repoint.
- Reports: Claude scratchpad rc1130/S81.md, grt/S81.md, drt/REVIEW.md (rtx-pro /tmp/claude-1000/-home-ubuntu-OpenTallas/d4c6ed1a-1073-4cec-8e4a-8d308402dd87/scratchpad/; temporary - copy what you need).
QC (live r002h2; r002i given to integrator for apply - check; r002j gate running epyc13 QC-R3-D2PIN):
- no_latch row (hub lanes/PATHCENSUS-QC-HEAD-row_nk_no_latch.py) may now go (schema in rt). cbn_q11 980->3 failing pins in-memory.
- HC read-split (OT_QC_HC_RDBANK) NOT to fold until production x-slice bench proves no write after go (bench lane stopped).
- Relaunch kits launched with seat release (23:21-01:09). Near-miss ECOs (native59 -0.29, slw_fw_v3 -4.3, rerouting) and slw_st_a_v1 pvf82a6c28 passing, needs export.
- PHYB window row in r002i (lanes 27->19 cycles accepted). phy_serdes_b follow-up stopped.
KV (live core8n; C1 green plan 0dfc26d0caac; C2 = C1 + pc ingress 4cf073695da8 + Row D 770863aa59e6 + hub_Eo region + clock-landing clear + KV-LOCKUP; apply as soon as green):
- 22:45 wave carries harmful defaults; clean doubles launched by intel2 loop (kv-int-r4/cleanloop.tsv; stop file cleanloop.stop). Resume loop resumeloop.py too.
- kv3_sys_c clean sign-off kit in CTS since 01:31.
- Reset reach holds (pv_v4/v8/v2e/v4e/v6e) need C2. pc reset residual needs one more generator stage (follow-on).
- KV-STREET pv re-seat row pushed 3473d3ff208; GRT probes on epyc2 unread.
HEAD (W13v applied 02:16): hd_lep0N_w full sign-off kit launched 02:24 (u_dsel -40.5 ps fix pending). hd_lep0N: gpl_td A/B on W13v base running (probes 1130003321 without, 1130025528 with); if without is hundreds of ps worse, restore gpl_td per type (row e2af0a361140) for the two lep0N types only. De-stack d9 (17c13552f3dc) and w1 probes running on epyc13 HEAD-LEP0N-R3.

## Tools built tonight
- Guaranteed-reach release OT_TOOLPLACE_BOUND_UM (a39654b2a26f, opt-in); 3-way compare on epyc10 TOOLPLACE-BOUNDED (A/B/C arms, t25/t23/leaf t12) - read results.
- Checks (report-only until calibrated): routecut.py (CHECK-ROUTECUT), kit_regcap.py, view_eol_rule.py, plan-key vs netlist (KEY_RESOLVE). TOOL-AB suite on epyc9 TOOL-AB/runA, finisher posts VERDICT lines to hub; commit verdict records.

## Lane ids (Claude session d4c6ed1a, resumable via SendMessage only from that session): see hub posts by lane name; Codex should take over by lane name from hub posts.

## OWNER DECISIONS 11-30 ~03:35 PST (owner's words to Claude COORD, quoted)
"1. enlarge the volume by 5TB. 2. what not move the fixtures to agidock archive or simply delete them? switch to automatic reviewer. cancel and restart them clean."
1. AGIdock /archive: grow by 5 TB (infrastructure action; Claude did not do it). After growth: re-queue the failed exports and let the INDEX fix (937bf74a62) re-append the hidden rows.
2. epyc7 l0-fixtures (510 G): owner asks why not move to the AGIdock archive or delete. COORD answer: the archive was full; it is a DeepSeek checkpoint used for ROM-weight exactness tests. Recommended: after the archive grows, copy to the archive with sha256 verify, then delete from epyc7 and repoint users. Await owner's choice.
3. KV: switch to the automatic placement reviewer (set KV auto_visual_review_skip to [] as QC; accepts legal placements better than -300 ps, holds the rest).
4. KV 22:45 core8n wave kits carrying harmful defaults (OT_TOOLPLACE_UNSEAT / regdup / tap assign; list hub lanes/KV-WAVE-ENV-1130.tsv): cancel those exact jobs and restart them clean on current rt (no seat release, no regdup, no tap assign). Keep the clean doubles already running; skip types whose clean double is already past placement.
