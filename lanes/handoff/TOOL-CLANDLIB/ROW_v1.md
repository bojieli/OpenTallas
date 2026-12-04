# Row CLAND-LIB-RECUT v1 (TOOL-CLANDLIB, 2026-12-03). Status: RE-CUT libs built, NOT published; REBUILD/RE-EXPORT list NOT launched.

Owners: KV-PUB-R6 / KV-INT-R3 (qwen_kvsys), QC-INT-R3 (qwen_compute). Nothing here was applied: no record, hold, plan, view or kit_wave entry changed.
Defect: landing .lib exported with the forwarded clock ideal (parent setup too pessimistic, hold too optimistic by the macro fclk insertion).
Export fix: main 4c25d3ab970. Read against: QC plan plan_roll_qwen_compute_r002m 081d10e99410; KV plan plan_row_KV-PUB-R5-F 11ede0580d2c.
Machine tables beside this file: ROW_v1.tsv (all 88 live cland masters), COUNTED_USERS.tsv, DIGESTS.tsv + digests/<die>/<master>/.

## (a) RE-CUT: 4 KV + 10 QC masters (lib-only view update; no rebuild, no re-route; LEF unchanged)
Per master in ROW_v1.tsv (part a-RECUT): old/new TT/FF lib sha256, routed ODB + SPEF sha256 and location, view sign-off record, fclk insertion TT/FF, new lib paths.
Verified 12-03 by hashing the files: old = bytes in the live wave view dirs (QC also = prov_view_sources dirs), new = census files, QC ODB+SPEF on AGIdock,
KV ODB+SPEF in the epyc8 kit dirs (KV ODB has no AGIdock copy; keep epyc8 fable-fix-kv-hub/r3/rk until published; rtx-pro copy per INDEX not checked). 0 mismatches with the census TSVs.
New libs live in intel2:/srv/opentallas-scratch2/claude/TOOL-CLANDLIB/census-{kv/newlibs,qc/corr}/ (ot-hold lease only to 12-04 18:23 PST, 24 h cap; durable copies of all 28 beside this file in newlibs/*.lib.gz, gunzip and check the sha).

### Files a publisher replaces (none of these view dirs is on main; they exist in the wave trees)
- wave source tree (in a new sealed snapshot, never in place in the sealed one): <wave_view_dir>/<m>_tt.lib and _ff.lib (ROW_v1.tsv column wave_view_dir)
- beside them, files that record the OLD lib sha (regenerate with the stock export, do not hand edit): QC provenance.json; KV provenance.json, clock_contract.json, landing_evidence/{manifest,provenance}.json
- new sidecar <m>.odb.sha (from digests/)
- QC only: coord autopilot/kit_wave.json dies.qwen_compute.prov_view_sources[<m>][0] host:dir (column prov_view_sources_dir; holds the old bytes now)

### Digest consequences (stock kit-wave functions from rt 41d42dad56ae, run on the live plans; nothing published)
- SAME relative lib paths (recommended): the plan JSON does not change, so plan sha, every type block sha, norm block and die_ctx stay as they are (they hash the plan's strings; relative lib paths are not content-hashed).
  A lib-only swap is therefore invisible to block identity: no row is relaunched or re-checked by itself. The publisher must name the touched types below. Wave probe prov_deps has no item on these 14 today.
- NEW view dir paths (tried as <dir>_fclk1203): block + norm sha change for QC 21 items (11 user types + 10 core items) and KV 7 (3 user types + 4 cores); die_ctx unchanged;
  gate_scope touched QC 11 / KV 3 types (neighbours 58 / 11). This moves the counted users off their current-plan block, so it risks the current-plan count.
- Stock PRE-DIFF (plan_gate_pre.py check --tier block --base, rt 41d42dad56ae; candidate = symlink overlay of the live tree with only the TT/FF libs swapped, hub row/ov_{qc,kv} on epyc7):
  QC PASS, all classes, findings 0 / new 0 / inherited 0 (685 s). KV PASS on rt_launch_tree.sh launch trees with OT_PRE_INPUT_STOP=0, findings 0 / new 0 (183 s).
  (Two earlier KV attempts are not evidence: bare rt tools on the wave tree stopped at inherited SCHEMA input findings; the wave tree's own tool has no --tier.)
- KV publisher MUST regenerate the 4 clock_contract.json: they pin the OLD TT lib sha (view_lib_sha256), so with the new libs PRE CORETAPMEAN only LISTs "4 core view(s) ... carry no measured mean, not judged" (selected liberty does not match clock contract). PRE-DIFF does not count that LIST line.
- Not run: strict bind / LATCHECK / publish gate on the swapped views, die STA, merged DRC (LEF and layout unchanged).

### Touched user types in the live plans
- QC (11): counted, re-timed: sle_st_a_v1__cl67389ecd, sle_st_a_v1__cl989804f6__cl18eece69, sle_st_a_v2__pv30dda31f__pv88773f93, sle_st_a_v2__pv30dda31f__pvd2ec7769, slw_st_a_v1__clb036e152, slw_st_a_v1__clfc5867a6__pvdf8e5ca4, slw_st_a_v1__clfc5867a6__pvf82a6c28, slw_st_a_v2__cl9f076a5c.
  Not counted (must bind the new libs when built): sle_st_a_v1__cl989804f6__cled3c1d7b, sle_st_a_v2__pv4242de79, slw_st_a_v2__clf4365a62.
- KV (3): kv3_hub_Ei (counted); kv3_hub_Eo, kv3_hub_Wo (not counted; bind the new libs, check port hold at die level).

### Counted user records, re-timed with the new libs (COUNTED_USERS.tsv; EXACT frames)
- QC 10 records / 8 units: PASS. FF internal hold 0 violations; port->macro FF hold 335..338 -> 176..180 ps; TT setup unchanged or better (-12..-6 -> -11.9..+116.7). Keep signed with an addendum pointing here; no rebuild.
- KV kv3_hub_Ei c3137ebd747b / 9211217c700f: internal FF hold 0 violations; TT setup -27.07 -> +12.54 / -36.42 -> +11.30; PORT-start FF hold at the landing d / t_rst_n pins +36.78 -> -102.33 (3514 endpoints) / +39.25 -> -103.00 (3523).
  PENDING PARENT/SEAM HOLD, to be closed at the parent/die seam. No do-not-count row (parent lane decision); count unchanged. Block FF port WNS already recorded -437.92 / -461.04. Third record 05982b18 is flat (no landing macro).

## (b) REBUILD / RE-EXPORT on main >= 4c25d3ab970: the other 74 hard forwarded-clock landing masters of the live plans
All 88 live cland libs carry fclk-referenced setup/hold arcs. All 88 masters are in the count cache (the masters themselves are signed). The 74 not in (a) were exported before the fix with the clk-only block, so they are stale by construction (not individually re-measured).
Do not launch from this row; KV-PUB-R6 / QC-INT-R3 do it as part of their cut. A new export must come from a checkout >= 4c25d3ab970 or a newly generated corners.tcl (old kits keep their old corners.tcl).

### b1: the HG landing masters (8 listed; the nine placed, uncounted HG kits)
Correction to the earlier "routed DB gone / rebuild" statement: for 7 of them the routed ODB + SPEF of the view's own sign-off record are on AGIdock (hashed 12-03; paths in ROW_v1.tsv):
kv_cland_w1063_ew_dbe00, w257_ew_69586, w257_ns_69586, w268_ns_87877, w523_ns_23deb, w573_ns_a0a9f, w652_ns_2a350. They are not at their kit paths on the live hosts.
So a lib-only re-cut as in (a) looks possible for these 7. NOT done and NOT frame-proofed here: require the shipped re-export 0-diff before using a re-cut; otherwise rebuild.
kv_cland_w1057_ew_94a44: its view DB 3b7aecc7 is not on AGIdock (SPEF only) or at its kit path on the live hosts; INDEX lists it on rtx-pro (not checked). Fetch + re-cut, else rebuild.
Unbuilt/uncounted users: kv3_hg_v1__r889141819, kv3_hg_v1__r8dffc461a, kv3_hg_v1p2, kv3_hg_v3, kv3_hg_v1p3__r838481cd7, kv3_hg_v1p3__r8c662a835, kv3_hg_v1p4, kv3_hg_v1p5, kv3_hg_v1p6
(full live user list of each master, including kv3_hg, other kv3_hg_*, kv3_hgi_* and kv3_pv_* types, in ROW_v1.tsv; none is counted).
After the masters are renewed the parents must bind the new libs: setup at the d pins improves by the fclk insertion (inferred TT 105-181 / FF 72-141 ps, KV-HGLAND, not measured on the re-cut) and PORT hold gets worse by it: check it at die level.

### b2: other live masters (ROW_v1.tsv part b2-OTHER, status column says where each DB is)
- KV 36: 17 DB on AGIdock, 12 DB in live kit dirs, 7 ODB found in neither (INDEX: rtx-pro, not checked)
- QC 30: 26 DB on AGIdock, 4 ODB (qc_cland_w515_n_d8_{nb,rsf}_codex, qc_cland_w517_s_d4_bci{00,10}_codex) found in neither (INDEX: rtx-pro, not checked)
No counted parent instantiates any b2 master as a hard forwarded-clock macro (census-kv / census-qc), so none needs a user re-time today.

## Item for QC-INT-R3: two archive identities are wrong
| element name | what AGIdock /archive/opentallas-signed-1114/qwen_compute/<name> and its INDEX rows hold | the element's own record (the live view's source) |
|---|---|---|
| sta_cland_w515_s_s10 | the _s10_1 record: signoff cfef9773, ODB 5a3a9d44, SPEF 74cff76b (all three identical to the _s10_1 dir) | 36a5cc1fb467 SIGNED, ODB b12800051d24, SPEF 7574279bc46c |
| sle_cland_w517_n_s10 | the _s10_1 record: signoff 77ba33ad (verdict LOCAL_PASS_NEEDS_PARENT), ODB d252a0b3, SPEF 4739991e (identical to the _s10_1 dir) | bc6130f064dd SIGNED, ODB dfa901519e28, SPEF 433b73df31c6 |
The own records are intact: signed-store records 36a5cc1f / bc6130f0, ODB+SPEF hashed on AGIdock under /archive/opentallas-signed-1106/intel1/srv/opentallas-scratch2/claude/die-qc-103/rk2/<name>/..., and in the kit dirs on epyc2/7/8/9/10 and intel1.
s10 and s10_1 are different masters (different LEF and plan pins). The current-plan count references the own kit sign-offs; the 1114 element dirs / INDEX (explorer, any-plan view, rtx export path) show the _s10_1 layout under the s10 names.
Wanted: re-export both elements from their own records with the stock export (nothing was edited here). The same check over all 88 live masters found only these two.

## SIGNOFF-INTEG digests
DIGESTS.tsv (VERIFY.tsv columns; tree=recut; gds_sha_check empty: no core GDS cut here) and digests/<die>/<m>/{<m>.odb.sha, EVIDENCE.<m>.txt}; tt_in/ff_in are the NEW lib sha prefixes.
