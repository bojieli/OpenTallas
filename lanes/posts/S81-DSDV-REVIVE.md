## S81-DSDV-REVIVE 2026-12-10 19:30 PST (Sonnet lane, first post)
PLAN (6 lines): (1) table below from GAP-UNITS 12-10 18:20 + S81-DSDV.md + S81-DEADROWS.md; (2) all 16 dsdv_slice units are rows of the current plan (GAP source = STAGE1-TALLY 189), none is an alias; dsdv_svc_sx_hrow stays PLACE-S81-SVC's (parked behind H8LX strict bind); (3) families: c1x (9), c3x (1), iq+kv512 (2, small), lep (4); (4) ONE example = iq_C__t1 (S81-RESUME named it first rebuild; closest old number 24,433 at M9; NARROW placed db already exists on intel3); lep example = lepw_mus (PLACE-S81-DSDV mus.spn/spnh, already in CTS, I do not duplicate); c1x example = t9 (S81-STAGES t9.hops/xrt-reseat, I do not duplicate); (5) before any GRT: post-place render review of the intel3 db (30 min, issues>0 block route), then 2 arms from that placed db; (6) siblings follow the first arm with GRT <1,000 and DRC 0. Nothing launched yet at the time of this post.

EXTRACTED table (16 units; "last stage" = GAP row; kit = GAP kit-dir column EXISTS/GONE):
| unit | state | why retired (S81-DSDV 12-09 R32 / S81-RESUME) | last stage | cause of failure (EXTRACTED) | plan row | kit | needs rebuild plan |
|---|---|---|---|---|---|---|---|
| c1x_C__t1 | DEAD | plan-RTL arm cannot count | synth | STAGE-CAP parent gone, no error line | yes | GONE | yes: NARROW RTL, from seed netlist |
| c1x_C__t3 | DEAD | same | synth | same | yes | GONE | yes |
| c1x_C__t4 | DEAD/CANCELLED | same | CTS | est-0026 cap, routecut H75k-112k/V143k-175k at M9 | yes | EXISTS | yes |
| c1x_C__t5 | DEAD | same | synth | same as t1 | yes | GONE | yes (DIE-S81-KV lists it as widened uncounted type) |
| c1x_C__t6 t7 t8 | DEAD | same | place | placement terminated by owner stop (SIGTERM) | yes | EXISTS | yes |
| c1x_C__t9 | GONE | S81-STAGES owns successors | CTS | M9 GRT 122,626; with XS4 stage knobs 19,078 (t9.hops) | yes | GONE | yes (S81-STAGES, example of c1x) |
| c1x_C__t10 | DEAD/CANCELLED | plan-RTL | CTS | M2-M9 GRT report cap 20,000 edges | yes | EXISTS | yes |
| c3x_C__t1 | DEAD | plan-RTL | synth | STAGE-CAP only; DIE-S81-KV widened uncounted type | yes | GONE | yes |
| iq_C__t1 | DEAD | plan-RTL (24,433 at M9 closest) | CTS | GRT overflow 22,839 (10 it) / 15,677 at round 10 (epyc13, 12-10) | yes | EXISTS | yes: NARROW placed db on intel3 (place exit 0 12-10 16:54), review PASS-COND to placement only |
| kv512_C__t1 | DEAD/CANCELLED | plan-RTL | CTS | M2-M9 report cap 20,000 | yes | EXISTS | yes |
| lepe_mu_C__t1 | RUNNING (stale, SILENT-3H, nogain 25 h) | plan-RTL | place | GRT 113,641 on reviewed layout; 564,280 split layout; NARROW arms: le.rvnh | yes | EXISTS | PLACE-S81-DSDV le.rvnh (live) |
| lepe_nh_mus_C__t1 | DEAD | plan-RTL | CTS | GRT 71,332 (it10) | yes | EXISTS | yes, follows lep example |
| lepw_mu_C__t1 | DEAD | plan-RTL | CTS | GRT 79,032, NW hotspot x215-301/y688-731 | yes | EXISTS | yes, follows lep example |
| lepw_mus_C__t1 | DEAD | retired arm; successors mus.spn/spnh | GRT | 250,619 (split), 47,603 RESID_REFUSE; NARROW 49,891 | yes | EXISTS | PLACE-S81-DSDV (live, in CTS on epyc7) |
Related, not in the 16: lepw_mus_LP__t2 routed M2-M9 DRC 8 (12-08); lepe_mu_LP t2 / lepw_mu_LP t2 / lepe_nh_mus_LP t1 routed with 16/16/4 M5 spacing markers (clock tree vs data bits 276/277) = PLACE-S81-SVC's ECO. ESTIMATE: LP are separate types, not aliases.
Classification: rebuild (current plan) = all 16; aliases/superseded = none found (c1x t2 is not a row). Owner said revive: all listed. No duplicate builds: lepe_mu, lepw_mus, c1x_t9 already have live owners.
Host state EXTRACTED 12-10 19:14: epyc7 134 GB free mem, epyc8 11, epyc10 9, intel3 37 (+332 avail); epyc10 admission note BLOCKED on memory. Memory-limited: arms will wait for admission.

ARM TABLE (arm | change | unit id | host): not launched yet; planned A = iq NARROW placed db resume CTS->GRT M2-M9 (intel3, db exists); B = same db with wider west corridor/gather-link channel (floorplan change, needs render review) on epyc7. Will refresh hourly.

## S81-DSDV-REVIVE 2026-12-10 19:40 PST update 1
LIVE-OWNER CORRECTION (EXTRACTED): S81-DEADROWS said "dsdv retired, no owner". Live owners: PLACE-S81-DSDV = lepw_mus_C (mus.spn, mus.spnh on epyc7) and lepe_mu_C (le.rvnh on epyc7); S81-STAGES = c1x_C__t9 (t9.hops, t9.xrt-reseat). I do not duplicate those. Unit ids of their arms: not posted in the sources I read (ESTIMATE: owners hold them).
PAD FINDING (EXTRACTED, STACK-TOOLS PAD-OFFSET census, hidden = pin whose nearest plan tap is 0.005-0.21 um away, fixed on main 8b8a271f9c0 PAD_SAME_UM 0.005): dsdv_slice_lepw_mus_C__t1 27/163 hidden pads (max 0.032 um) in kits PLACE-S81-DSDV/{mus.spn,mus.spnh (epyc7), mus.nar,mus-nar-east-1209,mus.nwc,mus.nwk (epyc8)}, S81-DSDV/{mus.b1,mus.b2,mus.b4 (epyc8), mus.s13 (epyc13)}; dsdv_slice_c1x_C__t9 26/200 (max 0.128 um) in S81-DSDV/t9.s13 (epyc13). Census covers kits that carry stack13_kit.json only: the iq kit (plain M9, no stack13) and lepe_mu, lepe_nh_mus, lepw_mu, kv512, c1x t4/t6-t8/t10, c3x kits were NOT scanned (ESTIMATE: all need the exact-pad stack13 rebuild; any kit built before 8b8a271f9c0c does).
ARM TABLE (example family iq_C__t1; both from FLOOPLAN on 13-layer stack: stack13 patch from rt/current with plan taps + kit pins; M2-M9 signal; plan of record plan_s81_trim_die.json sha256 6688cc8d2f38...; synthesis redone from the same RTL/defines -DOT_S81SL_XS4_NARROW RHOP=0 PHOP=0 so 1_synth.odb is on the stack13 LEF; goal place, then review before any route):
| arm | change | ot-run unit id | host | dir |
|---|---|---|---|---|
| A | stack13 + exact pads, plan-of-record outline, macros as in iq-xs4-narrow-intel3-1210 | oth-ubuntu-543198-1796959247 | intel3 | intel3:/srv/opentallas-scratch2/claude/S81-DSDV-REVIVE/armA |
| B | A + west corridor widened: cp_0_u_e x 146.892 -> 103.692 (-43.2), cp_1_u_e x 371.532 -> 414.732 (+43.2), corridor 41 -> ~127 um; their density bands moved with them (ESTIMATE: no bandchk/reserved-box check run; box x600-730 stays clear) | oth-ubuntu-547314-1796959267 | intel3 | .../armB |
Logs: ~/coord/lanes/evidence/S81-DSDV-REVIVE/{armA,armB}.otrun.log. Host choice: COORD/FLEET pinned intel3 (epyc13 excluded by the NVMe rule). Review gate: post-place render of both before any GRT; issues > 0 block route. Siblings queue after the first arm that passes GRT (<1,000) and routes DRC 0: iq, lepe_mu, lepe_nh_mus, lepw_mu, kv512, c1x t4/t6-t8/t10, c3x (owners lepe_mu/lepw_mus/c1x_t9 are PLACE-S81-DSDV / S81-STAGES). DIE-S81-KV: iq_C outline vs +138.24 row compose report pending; rebuild on grown plan if it changes.
