# KV (qwen_kvsys) cut plan for 11-30 09:00 PST

Planner read 21:27-21:32 PST 11-29 (hub clock). Read-only; nothing posted. Executor: KV-INT-R3 (Sonnet).
Sources: KV-INT-R3, KV-LANDREACH, KV-HOLD, KV-PCIN, KV-STREET, KV-SYSC, PROP-SEATKEY, PROP-CLKLAND, PROP-CLKTAPS, TOOL-WIREPIPE, TOOL-REGDUP posts; ROWS_FABLE-RC-KV_1129-1905.tsv; FABLE-FLOW-2043.md; CLASSES.tsv (21:03); CLOSURE.tsv; cut2100f/regate_rcs_r2.txt; sys_c kit files on epyc7/epyc8.
Not done: no plan JSON diffed (plans are 100 MB); no kit DB opened; row L has no post, read from its log only.

## 0. State now
- Live: core8n, plan e87c759f3a23, manifest 203891e46687, event KV-A5t9-g6v6r3-c2100f-1127, applied 21:18. OBS1_COMPAT=1 is already live with it: nothing to compose, only keep it and assert it in peer_abi.
- Live bind _bind_1128200824 is dd297-stamped: kits die at gen (relay_depth.bound_file) and GENDRY fails on pv_v2ne / pv_v7e. Rebind on rt de668f42ab80 running (intel1 unit postbind-qwen_kvsys-1129211930, auto-adopt, ETA about 22:20). All 91 items held by BINDFIX until then.
- Already applied by kit_wave edit at 21:19: 43 item_env inherit entries (M8 grant for 15 pv E pieces, 22 pc, 6 hg), 46 stale holds released.
- rt/current moved 6 times in 3 h. Disk: epyc8 408 GB free (95%), intel2 299 GB (92%). epyc8 load 131; intel1 was load 3/112 at 18:07.

## 1. Base and compose order
Base = live core8n e87c759f3a23 on the NEW rt/current rebind (not _bind_1128200824). Pin ONE rt for the whole compose and every gate; it must contain 87c3b4b35ed / 07a91073cb1 (bound_modfile), afaa1e1194b (seat_match + rows_kv_rlyi_selrep_seats.py), de668f42ab8 (ingress_bus schema), 286706d7bf3 (latch strip), 0a42f7a59a9e (normalize fix). If rt/current lacks 87c3b4b35ed at 22:30, stage main as a private rt and pin that.
Run every step with OT_WIREPIPE=0 (or OT_WIREPIPE_SCOPE=touched): with it on, normalize restages hg_v3/hgi_v6-8 and strict bind fails on L663 (41 stations vs table 36).
Every PRE uses --elab-dir = the step's own bind out (11-29 02:34 lesson).

| # | Row | Sha | Touches | State | Action |
|---|-----|-----|---------|-------|--------|
| 1 | R-SEATKEY2 | c3871b48e5ad | drops 168 relay-seat keys, 22 types (hg 144, pv 22, sys_SD 2) | ROW-READY on core8n, replay green | apply first (ledger row 0); drop list seatkey2.drop_list |
| 2 | ACE5B3 (rows A/C/E + rcv + seam fix) | 63391483ec4b | pv landings, landing_raw_branches (119 branches / 18 pv types), internal_stations | ROW-READY 06:25, v2 07:47; QC-neutral (LATCHECK delta {}) | apply as lineage base; it is the carrier of rows S/L and the only measured pv setup gain (kv3_pv CTS -970 -> -231 / -128) |
| 3 | tapreach10 | 99f5faa3097c | clock taps + fs_ raw branches, 16 pv types | ROW-READY on plain core8n | RE-DERIVE on step 2 (stock script, epyc8 kv-int-r3/taps/F10); do not merge the plan file |
| 4 | kv3_pv ports (tap derive) | bedd7067afa8 | kv3_pv taps; needs sidecar_reattached.json 39283781de94 | READY on D 5bee only | PROP-CLKTAPS re-derives on step 3; then ONE collector_reattach for steps 3+4 |
| 5 | holdtap | 95d58da2510a | clock.tap_offset.per_port_ps, 15 pv*e types | green on core8n | row_holdtap.py, then tap_offset_cover.py fill (7 types get 1-8 new ports) |
| 6 | clock landing (C-CLK-LAND-OBS) | row script 3e471a2555e3 | landing sites, declared drops reset_tree_anchor.relays + collector_tree | KV gate18 not posted READY | run last of the clock rows (it moves what 3-5 add); 120 um cap |
| 7 | Row G + seat keys | 698f769ece0f + script -> 23dfc9d81c8f | relay_sites on 24 pv types (55 s_r -> 495 s_rc), 0 cycles | UNGATED, UNPROBED | conditional, see gate G-ROWG |
| 8 | holdan | ee118514e6bc | hgi anchor_latch | gates green, effect UNMEASURED; needs the anchor_latch schema line on main | conditional, see gate G-HOLDAN |
| 9 | pc ingress (not in the ask, disjoint) | 88db74b19a6f (pcraw3 -> pclat2 -> ingress) | 24 pc types, +415 sink rows, pc_landing_extra 3 | gates rc 0 at 20:50, no ROW-READY post | optional add; touches no pv/hg type. Check pc_landing_extra 3 for a pair-image change before taking it (UNSURE) |

Order reason: drops first, then the lineage that rewrites pv landings, then everything that adds taps, then offsets (need the final port set), then landing clear, then non-clock seats.

## 2. Conflicts
1. ACE5B3 vs tapreach10: both write clock.landing_raw_branches on the same pv types (KV-LANDREACH 19:31 expects KEYCLASH / DERIVEDNAME / LANDREMAP). Decision: ACE5B3 is the base and tapreach is re-run on it. Reason: tapreach is one stock script; ACE5B3 is five rows and cannot be rebased tonight. This differs from KV-LANDREACH's 19:31 advice (tapreach10 first), which covered row S only. If the re-derive is not green by 02:30, drop tapreach: ACE5B3 alone already measures RSTREACH 0 FAIL, 0 FSTART pins over 405 um (worst 301.4), so C-RST-RELAY-REACH still closes; only the extra taps are lost.
2. tapreach10 vs kv3_pv ports vs PROP-CLKTAPS density ports: all add taps on kv3_pv (+ C-TAP-SPACING-DENSITY-ADDED on pv_v1e clk_t142 and 12 pc/hub types). Tap numbering feeds the eW_sidecar collector event (C-SIDECAR-TAPNUM, pv_v2ne / pv_v7e). One sidecar regen after the last tap row, never one per row.
3. holdtap covers only ports that exist: run it after steps 3-4, then the cover fill.
4. Row S (596bd8c4b73c) changes the pair image (HOST_REC_RT 158 -> 161, D2D_TXDP_K[1] 162 -> 165, image 207b6b372e7d) and re-lands sys_c lane L751 70 -> 73. peer_abi reads MISMATCH until QC binds it, and it would void a kv3_sys_c sign-off made tonight.
5. WIREPIPE ops 9e3ac8576ed7 are old-checked against D 5bee: they refuse on core8n. The L663 reprice defect (REPRICE changed 0) has no owner (TOOL-WIREPIPE is dead).
6. Sealed tree vs kit launches: any kit on rt >= 4be3 hardlinks 95 tool files of the pub tree (C-RTLAUNCH-HARDLINK-PARTNER); this refused the 21:00:30 apply. Check nlink on all 7 hosts at 08:40.

## 3. Gates and durations (measured tonight)
- G0 alone: 5-6 min (epyc8, 8 threads).
- Row gate (apply + G0 + strict bind + LATCHECK + PRE): 25-45 min (KV-PCIN 1519 s; PROP-SEATKEY 2715 s).
- Full re-gate (G0, strict bind 48 thr, LATCHECK 2746, peer, PRE, PRE_HUBC): about 60 min (intel1, 18:07 -> 19:08).
- Stock post-bind: about 60 min. Row L generation: 51 min. kv3_pv place probe: about 2 h. kv3_sys_c place -> sign-off: 4.6 h (13:13 -> 17:49).

Schedule (PST):
| When | What | Who |
|------|------|-----|
| 21:45 | Name the base to the row owners (PROP-CLKTAPS, PROP-CLKLAND, KV-HOLD, KV-LANDREACH). Pin the rt. | KV-INT-R3 |
| 21:45 | START insurance gate F-MIN = core8n + R-SEATKEY2 only (full re-gate, intel1) | KV-INT-R3 |
| 21:45 | START kv3_sys_c fixes and relaunch (section 5.1) | KV-INT-R3 / TOOL-ORPATCH |
| 22:20 | Rebind adopted -> BINDFIX release; gen_lint on kv3_sys_c with the new bind (10 min): do the 8 u_reset_regions.rst_n[4]__rsN keys resolve? | KV-INT-R3 |
| 22:30-00:30 | Stage C1: steps 1, 2, 3, 5 (G0 after each, one bind at the end) | KV-INT-R3 (+ KV-TAPS script) |
| by 01:00 | START kv3_pv place probe, two arms on C1: Row G + seat keys ON / OFF | KV-INT-R3 |
| 00:30-02:30 | Stage C2: steps 4, 6, 9 on C1, then the single collector_reattach | PROP-CLKTAPS, PROP-CLKLAND, KV-PCIN |
| 03:00 | FREEZE the form. Rows not green now are out. Read the Row G probe. | KV-INT-R3 |
| 03:00-04:15 | Full re-gate #1 on the frozen form; own-bind PRE RSTREACH must be 0 FAIL | KV-INT-R3 |
| 03:00-03:30 | Two independent plan-visual reviews of the composed render (owner 11-26 rule) | Fable + Opus, self-launched |
| 05:00-06:15 | Re-gate #2 slot (only if #1 needed a fix) | KV-INT-R3 |
| 06:15-07:15 | Replicate tree + bind to all 7 gen hosts; stock tree_check on all 7 | KV-INT-R3 |
| 07:30 | publish_gate (peer_abi vs live QC 77f2, OBS1_COMPAT=1) | KV-INT-R3 |
| 08:00 | Faked-clock dry of the armed apply | KV-INT-R3 |
| 08:40 | nlink / SRC_MANIFEST verify on 7 hosts; ask lanes to launch no private kits 08:40-09:05 | KV-INT-R3 |
| 09:00:30 | Guarded apply; then stock post-bind, probes on every changed pv type | KV-INT-R3 |

Conditional gates:
- G-ROWG: Row G goes in only if the ON arm shows SEAT-MISS 0 of 1274 and select->r0.b worst no worse than OFF (stock was -238.2). Else out, next cut.
- G-HOLDAN: holdan goes in only if the hgi_v4 anchor_latch CTS probe has a result by 03:00 that is no worse, and the schema line is on the pinned rt.
- Run gates on intel1 where possible; epyc8 is at 95% disk and load 131. Each fork holds a 100 MB plan plus a bind; ot-delete own forks after each step.

## 4. Left out and why
| Row | Why | Target |
|-----|-----|--------|
| Row S 596bd8c4b73c | pair image change: joint KV+QC form; QC has no applied r002h; also re-lands sys_c L751 | 11-30 21:00 with QC, regenerated on the 09:00 form (KV-LANDREACH) |
| Row L (landseat, on S) | no ROW-READY; L4 log: FAILTYPE landremap kv3_hgi_v3 (12 anchored relays outside tolerance); L5 running; sits on S | with S |
| WIREPIPE 9e3ac8576ed7 | wrong base, L663 reprice unowned; only 5 hg/hgi ft slots (464-485 um) | 21:00; owner to name: TOOL-REGDUP (has wire_pipe.py) |
| holdab (Row B) | KV-HOLD measured no gain | dropped |
| kv3_pv_v8 ports | 1 bind error (cland_reset_ft1_i D=rst_rl_20 vs rst_rl_23) | PROP-CLKTAPS open |
| pv_v3e ist16 (1664 um) | sibling set holds a signed type | needs a ruling |
| Row D (RSTART reach, +2 relays ahead of u_cland_rstart_tx) | not built; no live owner seen | see 5.2 |
| hub_Wi ring6e 1cd4b829729f, LEG405 ops 0ae5be0c7fb7 (old ledger rows 11 and 9) | not in the ask; gated on older rts; state on core8n not read | KV-INT-R3 to decide |

## 5. Top closure blockers
### 5.1 kv3_sys_c sign-off (nearest KV sign-off)
- Evidence: PILOT-TOOLPLACE arm D on plan D routed DRC 0, setup TT -22.31 (inside -42), but NOT SIGNED: hold_ff -1.79 ps (1 violator) and probe_through (probe kit). Parent: NEEDS_PARENT (cland_tstart_in -> u_cland_origin -14.9 to -16.3 FF).
- FINDING: the non-probe sign-off twin (epyc7 private/KV-INT-R3/kv3_sys_c_1130032317) did NOT run. result.json at 19:38: LAUNCH-REFUSED, ENV-EFFECT OT_ECO_IMAGE='openroad/orfs:asap7lock-ot3' KNOB-NOT-REACHED. No process, no file after 19:38. I found no post reporting this. No kv3_sys_c sign-off kit is in flight.
- Fixes, all tonight:
  1. P-ECO-IMAGE-NOT-KIT-IMAGE: eco_loop.py line 83, eco2/eco2_run.sh line 11, post_route_drv/prd_run.sh line 21 read ${OT_ORFS_IMAGE:-...asap7lock}; make them read <kit>/orfs_image.json. Without it the 1-violator hold ECO dies in 9 s. Owner TOOL-ORPATCH (image owner), KV-INT-R3 pushes.
  2. Relaunch non-probe kv3_sys_c on live core8n after the 22:20 rebind, without the OT_ECO_IMAGE knob, all-tools env (multi-VT, ot3 image), goal route. Start by 23:00 for a record about 04:00.
  3. Seat keys: if gen_lint still shows the 8 UNKNOWN reset-region keys after the rebind, a key row is needed and none exists (PROP-SEATKEY lane ended): KV-INT-R3 writes it into step 1.
  4. Parent hold: PARENT-HOLD lane runs io_hold_parent for sys_c (class C-PARENT-SEAM-HOLD, KV 29 names).
- Keep the 09:00 form off sys_c (this is why row S is out), so a record made tonight stays on the current plan.
- Structural: cone depth closes with multi-VT (default on main); nothing else structural is open on this type.

### 5.2 pv setup (C-PV-CLKRST-WNS and siblings)
- Evidence: kv3_pv CTS -231 / -128 on ACE5 arms, but GRT TT estimate -502 to -536 on 4 arms (FAIL_POSTCTS). E pieces: pv_v6ne -1538, pv_v4e -1045 -> -1186 at GRT, pv_v1n -1303.
- Causes and fixes:
  - FSTART raw chain cland_origin -> rstart_tx, 62 buffers: Row D. OWNER NEEDED; propose KV-LANDREACH (reset-reach generators). Biggest single open item.
  - Latch legs: fixed in tool (286706d7bf3, rt 128c): 436 -> 36 violating ends on replay. Needs one kv3_pv kit to confirm.
  - select -> r0.b -878: Row G + per-bit seats (step 7).
  - Soft-cell fanout reach (59 types, 538 legs): row S, joint with QC at 21:00.
  - E pieces built M7-only: item_env fix applied 21:19; tap offsets = holdtap (step 5).
  - CTS -> GRT loss of about 300 ps: rc_wire_cal v6 (on main) plus the congestion fix in 5.3.
- Owner: KV-INT-R3 for the form; KV-LANDREACH rows D and S; KV-HOLD offsets.
- Multi-VT (owner 11-29) gains 440 ps on v6ne only; it does not close these.

### 5.3 Congestion (C-STREET)
- Evidence (GRT estimate): pv_v4e overflow 3,813,072 (40.6%), pv_v6ne 394,695 (33.6%), both built without M8; kv3_pv 119,555 (17.8%) / 80,574 with M6-M8 net layers, 84% in one 240x160 um blob.
- Fixes: (1) env inherit, applied: re-measure with KV-STREET probes v6ne B/D and v4e B on epyc9. (2) kv3_pv blob: OT_GPL_SPARSE_DENSITY=0.2 + OT_GPL_SPARSE_PAD=2 (bd9a7cb5676) as item_env on the pv family once probe C lands. Both are config, no plan row, no cut needed.
- Still structural if the probes do not clear it: 56 ft slots over the pair bodies at y 1130-1220 (pair LEF OBS M1-M7, pins on one face) -> street row or outline growth (pre-approved). Also open: hgi_v4 hotspot 5.12 at x~960, hub_Wi street 2.8 at y~1180.
- Owner: KV-STREET; KV-INT-R3 applies the item_env.

## 6. Fallback ladder
1. FULL: steps 1-6, plus 7/8/9 where their gates pass.
2. MID (if tap rows clash): steps 1, 2, 5. Decide at 02:30.
3. MIN: core8n + R-SEATKEY2 (gate started 21:45, green by about 23:00). Unblocks hg x13 gen_lint.
4. None green by 07:30: DEFERRED with owner and ETA in the cut row; core8n stays live; rows merge as soon as green (owner 11-28: merge fixes ASAP, no cut wait).
Never apply on a bind older than the 22:20 rebind, and never with peer_abi MISMATCH.

## 7. Open decisions for COORD (recommendation = easiest closure)
1. Base order ACE5B3 -> tapreach re-derive (section 2.1). Recommend yes.
2. Owner for Row D and for the WIREPIPE rebase. Recommend KV-LANDREACH and TOOL-REGDUP.
3. Row S/L: joint KV+QC form at 21:00 11-30. Recommend yes; QC-INT must take image 207b6b372e7d.
