# KV-BAND-CENSUS (lane post)

## 2026-12-16 ~04:45 PST KV-BAND-CENSUS -> COORD (READ-ONLY; no plan changed, no process stopped)

Clock-landing band census of **every type in all four die plans of record**, two independent defect classes measured.
Reproduces KV-PV-REBUILD's KV result exactly (2,529 reach-measured bands, **213 over 402.84 um in 64 types**) and extends it to
S81, QC and HEAD.

**Census TSV: `intel2:~/coord/lanes/BAND-CENSUS-1216.tsv`** (5,199 band rows, one per band, every die).
Evidence and scripts: `intel2:~/coord/lanes/evidence/kvbandcensus-1216/` (band_census_all.py, zero_why.py, plan_diff_kv.py,
per-die TSVs, FINAL-SUMMARY.txt, KV-REFLOOR-vs-C5.txt).

### 0. Which plan I measured, and the version-control finding (COORD asked for this prominently)

| die | plan of record measured | sha256 | host |
|---|---|---|---|
| KV | `.../KV-AREA/hgiland/c5land/varF8/out/view/tree/physical/die_plan/qwen_kvsys/plan_of_record/plan_row_KV-AREA-C5.json` | `8357b39a47656d5b…` | epyc10/7/13 (byte-identical copy read on intel1) |
| S81 | `.../S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203/physical/die_plan/s81/plan_s81_formG2g_nonsvc_1203.json` | `33aebeb712b43bdd` | epyc8 |
| QC | `.../kw45/snap_qwen_compute/qwen_compute_qc_r002t_1205_cland23_1209/…/plan_roll_qwen_compute_r002t.json` | `7180415f8a947cf4` | epyc8 |
| HEAD | `.../kw45/snap_s81_head/s81_head_r18w14a_1130/physical/die_plan/s81_head/prep/NF15f/prep_r18w14a_int_1130/source_plan.json` | `24ed59fea755d023` | epyc8 |

KV is the COUNTED plan (SLOT-OUTLINES / stage1_tally), not the launch plan — see section 5. S81/QC/HEAD: launcher and counter
agree on these files (PLAN-RECONCILE 12-15 §2, re-confirmed).

**NOT GIT-TRACKED — confirmed for every die.** `tools/autopilot/kit_wave_live_plan.py --all` on hub HEAD reports
`NOT-GIT-TRACKED` for qwen_compute, qwen_kvsys, s81 and s81_head, and `UNVERIFIABLE` for hbm: *"the live plan file was never a git
commit in this repo at any point — a physical/die_plan PR cannot reach it by any amount of merging; it was written directly into the
scratch tree by private-spec/refloor tooling."* The S81 lanes' report is correct and it is not S81-only. Consequences:

- Every recorded plan event on all four dies is a diff against a file with no commit history. There is no `git log` for a plan of
  record, no blame for who moved a band, and no way to prove a plan event was applied to the file the pipeline actually read.
- The repo's own `tools/die_plan/adopted_plans.json` points at four scratch paths, **none of which exists on any host I checked**
  (S81 `s81-b3-clk/ev/B6gG3b.json`, QC `die-qc-103/…/zz_s29_qc103_s4q6d.json`, HEAD `head-99/…/source_plan.json`, KV
  `kw45/src_kv_pin_0d0eec1e3a01/…/plan_c.json`) — so the one checked-in pointer to the plans of record is stale for all four dies.
- The plans are only on scratch (epyc8 at 96% full, epyc10 at 99%). Nothing but a host's disk holds the plan of record.

I changed nothing. If COORD wants a fix, the smallest one is to commit each plan of record (or its canonical sha) on `coord/state`
at every ADOPT and make `adopted_plans.json` the gate, which `test_adopted_plans_schema.py` already half-assumes.

### 1. Method (KV-PV-REBUILD's, unchanged, plus two area measures)

- **Reach.** pin = centre of the bus's **type-local port window** from `clock_landing_plan._bus_xy/_bus_geom` after
  `_fill_ft_windows(raw, path)` and `_fill_port_windows(raw, path, {"ports":[{"port": p["id"]} …]})`. far hop =
  max(|x−px|) over the rect's x corners + max(|y−py|) over its y corners (the FAR corner, as `rows_kv_pvbands.far_hop` and the
  contract's own `max_pin_to_band_hop_um`), max over rects. REACH = 405 − 2.16 = **402.84 um**. Every band is measured; no
  pin_class filter (filtering by `onface_STALE` under-counts, per KV-PV-REBUILD).
- **Area A — `adv_land_cap.band_fills`**, as COORD asked, with the x1.189 calibration from KV-PV-REBUILD's single measured
  failure. It checks out: `kv3_pv_v3 / i_vport_W_N_vo_d2` need 4,674.1 x 1.189 = **5,557.5 um2 vs band 5,490.2 um2, ratio 1.012** —
  the kit's 5,558 vs 5,490. **The constant has exactly one calibration point** and is marked as such in the TSV
  (`need_over_area_cal`, `fill_cal`).
- **Area B — `cland_band_fit`'s own measure** (KV-PV2NE's class): `macro_free_um2` = band rect minus `placement_boxes(t)`,
  rastered at one row pitch; `reserve_model` = 7.25 x bits + 125 um2; need = 1.25 x reserve. Validated against KV-PV2NE's
  `kv3_pv_v1e` numbers exactly (5,811.2 / 0 / 0 / 0 / 0 / 0 um2; reserve 7,781 and 2,068; need 9,726 and 2,585).

### 2. Counts per die

| die | bands | types | reach measured | **over 402.84 um** | types | counted bands | counted types | signed |
|---|---|---|---|---|---|---|---|---|
| KV | 2,624 | 93 | 2,529 | **213** | 64 | 152 | 49 | 0 |
| S81 | 1,247 | 264 | 988 | **33** | 17 | 4 | 3 | 0 |
| QC | 1,261 | 125 | 1,143 | **7** | 5 | 4 | 4 | 1 |
| HEAD | 67 | 25 | 67 | **0** | 0 | 0 | 0 | 0 |
| **all** | 5,199 | 507 | 4,727 | **253** | **86** | **160** | **56** | **1** |

Counted-and-over-reach carries **45,409 unregistered bits on KV, 2,966 on S81, 1,320 on QC**.

### 3. The zero-macro-free-area class (COORD extra 2) — it is much smaller than it first looks

Measured in all four dies. **The split that matters is whether the covering macro is the band's OWN `cl_<band>` hardened ring
child.** When a band is realised as a hardened cland macro, the band rect *is* that macro's footprint, nothing is placed in rows,
and zero macro-free area is by construction — `adv_land_cap` skips these deliberately ("realised as its own hard ring child: a
macro, not rows"). Separating the two (`zero_why.py`, columns `macro_cover_source` / `own_child_cover_um2` /
`foreign_cover_um2` / `area_verdict`):

| die | bands | hardened ring bands | soft bands | `adv_land_cap` BLOCKED/ZERO/SHORT (soft) | **foreign macro short (soft)** |
|---|---|---|---|---|---|
| KV | 2,624 | 418 | 2,206 | **1** (kv3_pv_v3, the measured failure) | **0** |
| S81 | 1,247 | 0 | 1,247 | **7** in 6 types | **0** |
| QC | 1,261 | 108 | 1,153 | **22** in 15 types | **0** |
| HEAD | 67 | 0 | 67 | 0 | 0 |

- Raw "macro-free = 0" counts before the split: KV 268 bands / 43 types, QC 23 / 5, S81 0, HEAD 0. **Of KV's 289 bands at or under
  1.25 x reserve, 284 are own-ring-child-only; of QC's 108, 87 are.** No soft band in any die is short because a *foreign* macro
  covers it.
- **This includes KV-PV2NE's `kv3_pv_v1e` finding.** Its 5 zero-macro-free bands are own-ring-child-only: own cover
  2,401.8 of 2,403.0 um2, **foreign cover 0.0**. Its own observation that moving the ring child raised
  `i_slg_E_N_rsp_d1` from 5,811 to 8,535 um2 confirms the cover is that child. So the "second defect class" does not survive the
  split — **recommend COORD not open repair lanes for it**, and that KV-PV2NE's band-reach gate PR not gate on macro-free area.
  I have told KV-PV2NE directly.
- The 26 bands that are genuinely overlapped by a sibling `cl_*` ring child (KV `hub_Ei/ft63_i` vs `ft64_i` 3,794 um2, QC
  `st_a` `x_fw_i`/`x_fw_ctl_i` 214-758 um2) are all hardened ring bands, i.e. two hardened ring macros whose footprints overlap.
  That is a real geometric conflict but not a placement-capacity one; it is in the TSV as `UNDERSIZED+foreign-overlap`.
- Caveat stated for honesty: the 7.25 x bits + 125 envelope is a KV (DIE-KV-64) calibration that `cland_band_fit` applies
  die-agnostically. I therefore do **not** report "band smaller than the envelope" as a defect on S81/QC/HEAD; those rows carry
  `band_undersized=yes` and nothing more.

### 3b. Third class: the recorded hop's provenance — measured in all four dies, and the hg cause found

KV-PV-REBUILD and KV-PV2NE both referred this class to me, with different counts (1,029 vs 662) because they compared against
different reference points. I measured the **three-way split** on all four dies, 0.5 um tolerance, reach-measured bands only.
Definition, from the code that first writes the field (`clock_landing_plan._storage_band`): far corner, Manhattan, **from the
type-local port window centre** (`_bus_xy`), max over rects.

| die | measured | WINDOW (matches the definition) | OWNPIN (matches its own recorded pin instead) | **NEITHER** |
|---|---|---|---|---|
| KV | 2,529 | 1,500 | 392 | **637** |
| S81 | 988 | 817 | 82 | **89** |
| QC | 1,143 | 349 | 40 | **754** |
| HEAD | 67 | 55 | 0 | **12** |
| **all** | **4,727** | **2,721** | **514** | **1,492** |

**My KV split is 1,500 / 392 / 637 — identical to KV-PV-REBUILD's, independently derived.** QC is proportionally the worst die
(754 of 1,143 match no reference point), and it had not been looked at.
Per-band list: `intel2:~/coord/lanes/evidence/kvbandcensus-1216/HOP-PROVENANCE-1216.tsv`.

**The two lanes' numbers do not conflict and the class is not a rounding artifact.** KV-PV-REBUILD's 1,029 answers "is the
recorded value the defined quantity"; KV-PV2NE's 662 answers "does it equal the hop from the band's own recorded pin". Both
published counts came from TSVs whose recomputed hop is rounded to 0.1 um, so KV-PV2NE rightly warned that a tight tolerance
against those files is meaningless (their 0.001-um run gave 2,484). I re-ran the split at **full precision, no rounding**
(`evidence/.../hop_exact.py`), which removes that artifact:

| tolerance (um) | WINDOW | OWNPIN | NEITHER | not the definition |
|---|---|---|---|---|
| 0.001 | 1,480 | 390 | 659 | **1,049** |
| 0.010 | 1,489 | 391 | 649 | 1,040 |
| 0.100 | 1,492 | 391 | 646 | 1,037 |
| 0.500 | 1,500 | 392 | 637 | 1,029 |
| 2.000 | 1,517 | 380 | 632 | 1,012 |

The class is **stable at 1,012-1,049 bands across four orders of magnitude of tolerance**; the 2,484 figure was an artifact of
the 0.1-um rounding in the published TSV, not of the plan. KV-PV2NE's 1,039 at 0.11 um sits exactly in this table. Every count
I publish states its tolerance; the per-die table above is at 0.5 um on hops rounded to 0.1 um.

**The hg cause that neither lane could explain: the delta is the type's own `frame_shift_um`.** C5 records
`frame_shift_um` per type (REFLOOR has `frame_shift_um: null` — the whole record is a C5-era addition). Two families:

- `kv3_hg` and its ~10 variants: `[0.0, 2540.16, [[654.001, 1270.08], [968.001, 1270.08]]]` — two cuts of **1270.08 um** each.
- `kv3_hgi`*, `kv3_hub_Ei`, `kv3_hub_Wi`, `kv3_io_cor`, `kv3_io_cor_v1`: `[112.32, 216.0]` — a plain shift of **112.32 um**.

The most common NEITHER deltas across all dies are **112.28 um (19 bands)**, then 84.96, then a tight cluster at
**1270.08 / 1278.68 / 1278.71 / 1292.22 um (10-11 bands each — one per hg variant)**. The deltas *are* the shift the type
received. So: on hg the x-growth CUTS moved the band rect (and the port window was correctly re-derived, hence
`pin_class=onface_inside`) while `max_pin_to_band_hop_um` was never re-written. It is the **exact mirror image** of the PV defect,
where the band and pin moved and the port window did not. `kv3_hg_v3/i_kvs_hroot_Q_o_cN` (recorded 254.88 vs 2,285.3) is the
two-cut case. I am stating the clustering as measured and the mechanism as strongly indicated, not proven band-by-band.

I agree with KV-PV-REBUILD that this must **not** become a gate in its present form (KV-PV2NE already built and dropped it from
PR #80 because it fails sound bands). The fix is to make one writer own the field: `rows_kv_pvbands.move_type`, `land_reach`,
`leaf_rules` and `cb_rows_s4q7` each recompute it from their own reference point, and the frame-shift rows do not recompute it at
all. Until then, **no tool and no count should read `max_pin_to_band_hop_um` as the reach number** — 2,006 of 4,727 bands carry a
value that is not the quantity the field is defined as.

### 4. Counted and affected — and the one signed-off unit

`stage1=yes` with an over-reach band: **160 bands in 56 types.** A counted unit whose bus crosses the die with no register is a
real defect even though it counts; these are the rows that matter most. Full list in the TSV
(`over_reach=yes AND stage1=yes`); the worst, by owner, in section 6.

**Signed off AND over reach: exactly one — QC `native59`, band `command_stage`, 6 bits, far hop 438.5 um** (35.7 um over).
It has no owner row in STAGE1-TALLY. 6 bits and 36 um over: real, small, and the cheapest item on this list.

No other signed unit in any die has an over-reach band. 22 signed QC units show `adv_land_cap` SHORT at need/area 1.06
(`sle_hc0`/`slw_hc0` `x_hc1_st_a_i`, `sle_hc1`/`slw_hc1` `rs_n0`/`rs_n1`) — these are soft bands at 1.06 x the x1.189-calibrated
estimate, i.e. just over the line on a one-point calibration, and they placed and signed. I flag them as WATCH, not defect.

### 5. KV launch vs counter: the real diff REFLOOR 5974a7f6 vs C5 8357b39a (COORD extra 1)

Full output: `evidence/kvbandcensus-1216/KV-REFLOOR-vs-C5.txt`. Not a sha compare — a field-by-field diff.

**Coverage is identical.** Both plans hold the same **93 types**, the same **175 partitions** (no renames, **no retypes**), the same
**4,663 port ids with identical endpoints**, and identical `buses`, `contents`, `cells` and **landing band NAME sets** in all 93
types. Nothing is added or dropped.

**What differs** (die outline 11,404.8 -> 19,077.12 x 27,043.2):

| field | types differing (of 93) |
|---|---|
| `outline_um` | 64 |
| `hard_cores` | 59 |
| landing band NAMES | **0** |
| band `rect_um` | 64 (1,663 of 2,624 bands move; worst `kv3_hub_Eo/i_astk_EN…ep_xo` 2,600.6 um) |
| band `max_pin_to_band_hop_um` | 54 |
| `internal_stations` | 61 |
| `reset` (taps) | 64 |
| `clock.taps` / `clock.tap_um` / `clock.added_taps` | 59 / 62 / 48 |
| `clock.landing_contract.pins` | 64 |
| `clock.die_bays_macro_halo_um` | **93 (all)** |
| ports with a different face/window | **2,106 of 4,663** |

122 of 175 partitions sit at a different origin. The **29 same-outline types** (`kv3_hroot`, 4 `kv3_pc__cl*`, 20 `kv3_pc_v1__*`,
`kv3_pc_v3`, `kv3_phy`, `kv3_phy_v1`, `kv3_sys_SD`, `kv3_sys_SD_v1`) differ **only** in `clock`, and only in the die-level keys
(`die_bays_macro_halo_um`, `die_islands_um`, `keepouts_um`, `sink_sites_um`), not in their landing contract.

**Were any COUNTED KV records built from REFLOOR? YES — 4, two of them signed off.** Joining STAGE1-TALLY `odb_sha256` ->
`DB-OUTLINE.tsv` DIEAREA against both plans' type outlines, over the 71 counted KV type records that are partition types:

| verdict | n | units |
|---|---|---|
| matches **C5 only** | 21 | hg, hg_v1p3 x3, hg_v1p6, hgi, hgi_v1 x2, hgi_v2 x2, hgi_v3..v8, hub_Ei, io_cor, io_cor_v1, pv_v12e, pve |
| matches **REFLOOR only** | **4** | **kv3_hub_Eo**, **kv3_io_ft (signed)**, **kv3_io_ft_v1 (signed)**, **kv3_sys_c** |
| same outline in both | 19 | hroot, 14 pc_v1, phy, phy_v1, sys_SD, sys_SD_v1 |
| matches neither | 0 | — |
| no DB-OUTLINE row (undeterminable) | 27 | hg_v1 x2, hg_v1p2, v1p4, v1p5, hub_Wo, pv, pv_v12, pv_v2, v2e, v2n, 4 pc, … |

So the desync has already reached the count: two **signed-off** KV records (`kv3_io_ft`, `kv3_io_ft_v1`) carry REFLOOR geometry,
and 27 more counted records cannot be attributed to either plan from the evidence on the hub.

**Would repointing kit_wave at C5 break any type? Structurally, no.** Same types, same partitions, same buses, same band names,
same port graph — no type loses a binding. What it does: 64 types get a new outline and moved cores/bands/stations/taps, all 93
get a new `clock` block, so the wave re-generates all 93 as changed (BIND-STALE / tool_skew churn on the 22+ counted `pc` units),
and the 4 REFLOOR-geometry records above become OUTLINE MISMATCH unless they keep the owner's 12-13 outline-owed mark. The real
blockers are the ones PLAN-RECONCILE listed and I confirm: the lineage rows that are **not** in 8357b39a (hub_Wi repack
`aad524cf`, owner shrink `58dbc382`, hg ectl widen `e6fa3554`, pv_v3 band `854ef6d4`/`f58f8393`/`050f19c4`, pv_v6 tap_group
`89415e5a`, varF9 `04337ec4`, and KV-PV-REBUILD's M9 grant, which is built on REFLOOR and must be ported), the owner's 12-12
shrink of io_cor/io_cor_v1/hub_Ei to 1,278.72 (C5 says 1,494.72), and `kit_rtl.plan_bind`'s 5 entries still pointing at
REFLOOR-KV/gate4/bind. **I did not change kit_wave.**

### 6. Per-owner table — over-reach bands (ASSIGN)

Owner from STAGE1-TALLY `owner`. "cnt" = types counted at stage 1. Bits = bits whose landing band is over reach.

| owner | die | bands | types | cnt | signed | worst | unregistered bits |
|---|---|---|---|---|---|---|---|
| **KV-AREA** | KV | 128 | 12 | 10 | 0 | `kv3_hg_v3/i_kvs_hroot_Q_o_cN` **2,285 um** | 23,237 |
| **KV-DISPATCH** | KV | 48 | 17 | 15 | 0 | `kv3_hub_C/i_pvw_N__u_sN_j_fault_d45` 1,244 um | 20,354 |
| **KV-PC** | KV | 20 | 20 | 18 | 0 | `kv3_pc_v3/i_kvs_hroot_Q_o_chN` 534 um | 5,952 |
| **KV-PV** | KV | 17 | 15 | 6 | 0 | `kv3_pv_v7/i_slg_W_N_rsp` 1,334 um | 9,763 |
| **S81-WIDEN-BIND** | S81 | 16 | 5 | 3 | 0 | `ot_s81sl_kv_leaf__t2/ft3_i` 1,230 um | 10,874 |
| **S81-SVC** | S81 | 12 | 9 | 0 | 0 | `svc_lo_dsdv_svc_rs__t7/unit_i1` 504 um | 13,741 |
| **S81-DSDV** | S81 | 5 | 3 | 0 | 0 | `dsdv_slice_c1x_C__t7/xring_i0` 979 um | 3,445 |
| **ATTEND** | QC | 5 | 3 | 2 | 0 | `sle_ctl__cla4f6f12f/flt_hc2_i` 506 um | 886 |
| **QC-PLACE** | QC | 1 | 1 | 1 | 0 | `sle_su_c/x_su_l1_p1_i` 440 um | 438 |
| **(no owner row)** | QC | 1 | 1 | 1 | **1** | `native59/command_stage` 438 um | 6 |

**Two distinct root causes, and they need different repairs.** KV-PV-REBUILD found the PV one (`frame_shift.shift_type` CUTS
leaves a port window that straddles a cut unmoved, so the recorded `collector_local_sources.pin_xy_um` is stale and the plan's own
reach check passes). The **hg / hub / pc / S81 / QC classes are the inverse**: the recorded PIN is correct (it equals the real
port-window centre) and the recorded HOP is the stale number. Example `kv3_hg_v3/i_kvs_hroot_Q_o_cN`: recorded pin
`[206.078, 1520.64]` = the real window centre, recorded hop **254.88 um**, actual far corner **2,285.3 um** from that same pin.
The band rect moved and no tool re-checked the hop. A gate that only re-derives the pin will not catch 128 of KV-AREA's 128 bands.

- KV-AREA owns the largest share and every one of its 12 types is the hop-stale class.
- KV-PV's 17 are the pin-stale class; KV-PV-REBUILD is repairing kv3_pv_v3/v7/v12/v4n/v4/v3e/v3ne/v2ne/v2e/v1/v1n/v6/v6n in plan
  events P8/P9; KV-PV2NE owns `kv3_pv_v1e/i_slg_E_N_rsp_d1`; **`kv3_pv_v8e/ft0_i` (1,056 bits, 530.5 um) is still unassigned.**
- `kv3_hub_C` (15 bands) and `kv3_hub_Wi` (11 bands) are the two biggest single unowned-by-a-repair-lane items; both are
  KV-DISPATCH-owned types and neither is counted yet.

### 7. What I did not do

Read-only throughout: no plan edited, no kit_wave edit, no process stopped, no PR. No repair started on any other lane's types.
Awaiting COORD's decision on repairs.

Lane answers given en route: KV-PC-STUCK (no `kv3_hg_v3` band within 391 um of its (2193,516)-(2236,559) GRT hot bin, and no hg_v3
band is zero-free-area — the band hypothesis for that hotspot is cleared).

## 2026-12-16 ~05:05 PST KV-BAND-CENSUS addendum (COORD decisions recorded; still read-only)

COORD accepted the census and asked for two named lists to be posted, plus a sizing caveat from KV-PV-REBUILD. Recorded here.

### A. The four COUNTED KV records built from REFLOOR geometry (two of them SIGNED)

Method: STAGE1-TALLY `odb_sha256` -> `DB-OUTLINE.tsv` DEF DIEAREA, compared with the type's `outline_um` in each plan.
COORD has ruled **do not repoint kit_wave**; these are recorded as a plan-identity fact, not a repair request.

| unit | owner | signed | DB DIEAREA | REFLOOR | C5 |
|---|---|---|---|---|---|
| `kv3_hub_Eo` | KV-DISPATCH | no | 1278.72 x 1676.16 | **1278.72 x 1676.16** | 3818.88 x 1676.16 |
| `kv3_io_ft` | (none) | **yes** | 1200.96 x 1036.8 | **1200.96 x 1036.8** | 3741.12 x 1036.8 |
| `kv3_io_ft_v1` | (none) | **yes** | 1278.72 x 1036.8 | **1278.72 x 1036.8** | 3818.88 x 1036.8 |
| `kv3_sys_c` | KV-DISPATCH | no | 2160.0 x 1036.8 | **2160.0 x 1036.8** | 4320.0 x 1036.8 |

For contrast: 21 counted records match **C5 only** (hg, hg_v1p3 x3, hg_v1p6, hgi, hgi_v1 x2, hgi_v2 x2, hgi_v3..v8, hub_Ei,
io_cor, io_cor_v1, pv_v12e, pve), 19 have the same outline in both plans (hroot, 14 pc_v1, phy, phy_v1, sys_SD, sys_SD_v1), and
**0 match neither**.

### B. The 27 COUNTED KV records that cannot be attributed to either plan (count-integrity gap)

These are `stage1=yes`, `kind=type` KV units whose `odb_sha256` has **no row in `DB-OUTLINE.tsv`**, so there is no recorded DEF
DIEAREA to compare against either plan. Their geometry provenance is unknown from hub evidence. COORD classes this as a
count-integrity gap, not a plan problem.

| owner | units |
|---|---|
| KV-AREA (5) | `kv3_hg_v1__r88f4bfb40`, `kv3_hg_v1__r8dffc461a`, `kv3_hg_v1p2`, `kv3_hg_v1p4`, `kv3_hg_v1p5` |
| KV-DISPATCH (1) | `kv3_hub_Wo` |
| KV-PC (5) | `kv3_pc__cl5a95b461__r85c02c25c`, `kv3_pc_v1__cl4ea58a5c__r877307f5d`, `kv3_pc_v1__cl7f648944__r8b2213035`, `kv3_pc_v1__cl7f648944__r8e7d31598`, `kv3_pc_v3` |
| KV-PV (16) | `kv3_pv`, `kv3_pv_v12`, `kv3_pv_v2`, `kv3_pv_v2e`, `kv3_pv_v2n`, `kv3_pv_v3n`, `kv3_pv_v3ne`, `kv3_pv_v4e`, `kv3_pv_v5`, `kv3_pv_v5ne`, `kv3_pv_v6e`, `kv3_pv_v6n`, `kv3_pv_v7`, `kv3_pv_v7e`, `kv3_pv_v8`, `kv3_pv_v8e` |

None of these 27 is signed off. 11 of them are also on the over-reach list (`kv3_pv_v7`, `v12`, `v3ne`, `v2e`, `v6n`, `v8e`,
`kv3_pc_v3`, `kv3_hg_v1__r88f4bfb40`, `r8dffc461a`, `kv3_hg_v1p2`, `v1p4`, `v1p5`).

### C. Sizing caveat on this census's area columns (KV-PV-REBUILD, via COORD): size from a MEASURED placer need, never a model

Three different quantities exist for the same band, and two of them are models:

| source | kv3_pv_v3 `i_vport_W_N_vo_d2` | nature |
|---|---|---|
| the placer, `3_3_place_gp.log` | "16703 cells, reserve need **5558.0 um2**, band area 5490.2" | **MEASURED** |
| `adv_land_cap.band_fills` raw demand | 4,674.1 um2 | model, **19% under** |
| x1.189 calibrated (this census's `need_over_area_cal`, `fill_cal`) | 4,674.1 x 1.189 = **5,557.5 um2** | model calibrated to that one measurement |
| `cland_band_fit.model_reserve` 1.25 x (7.25 x bits + 125) | a third quantity again | model, KV envelope |

So the x1.189 column reproduces the measured need on its single calibration point to 0.5 um2, and that is the only point it has.
**Anyone growing a band from `need_um2`, `reserve_model_um2` or `need_125_um2` will under-size it and the kit will fail at place
as kv3_pv_v3 did.** Every modelled column in `BAND-CENSUS-1216.tsv` is an estimate; a header note now says so in the file.
Also, per KV-PV-REBUILD: the placer's per-cell reserve is max(cell width, drive-family width) horizontally and
height/0.4 x spread vertically (`landing_placement.tcl cland_put_column:163`), and the drive-family width applies only when
`OT_CLAND_FIT_RESERVE` is `resize` or the pinslot fit is set (:282). Two runs of the same band can therefore legitimately print
different needs, so **a measured need must be recorded with that switch's value beside it**. The 5,558.0 above was measured with
`resize`.

### D. Agreement reached between the three measuring lanes

No disagreement is left on the hop class. KV-PV-REBUILD's sweep gives 1,016-1,049 bands, mine 1,012-1,049, across tolerances
0.001-2.0 um; KV-PV2NE's 662 answers "disagrees with its own pin" and 1,039 (at 0.11 um) answers "is not the defined quantity".
All three of us, and COORD, agree it must not become a gate check; `FRAME-CUTS` (a9262e5cf635ef892) owns the source fix and has
both the PV before/after and the hg clustering.

## 2026-12-16 ~05:20 PST KV-BAND-CENSUS: PR #87, the plan-of-record pointer becomes a gate

**PR #87** https://github.com/bojieli/OpenTallas/pull/87 — branch `claude/adopted-plans-gate-1216`, commit `a420f223` on
`origin/main f691df88`. **NOT merged and I will not merge it.**

### What it gates

All four paths in `tools/die_plan/adopted_plans.json` were stale: they named files that exist on **no host on the fleet**
(s81 `s81-b3-clk/ev/B6gG3b.json`, qwen_compute `die-qc-103/treeA/.../zz_s29_qc103_s4q6d.json`, s81_head
`head-99/prep21z20NF13a/prep/source_plan.json`, qwen_kvsys `kw45/src_kv_pin_0d0eec1e3a01/.../plan_c.json`). It is the only
checked-in pointer to the plans of record, and nothing noticed because the gate reading it did
`pytest.skip(f"{p} not on this host")` — a path that exists NOWHERE skips on EVERY host, forever, green.

Per **COORD-RULE-VACUOUS-CHECK-1216**, each entry now records the plan's path, the sha256 of its uncompressed json bytes,
the canonical (`type_overlay.plan_sha`) sha, and **the hosts it is known to live on**, which is exactly what lets the gate
tell "not here" from "nowhere". It now FAILS, where it used to skip, when: the record is malformed; the plan is present
here but its content sha does not match (a plan of record edited in place); the plan is absent here while the entry names
this host; an entry records no hosts at all; or no live entry is verifiable on any host. It prints the size of what it
examined. A host that genuinely holds none of the plans still skips the *content* checks — the real case the old skip
existed for — but never the *record* checks, so no run is vacuous.

`tools/die_plan/adopted_plans_record.py` writes an entry at ADOPT and refuses to write anything its own validator rejects.

### The records, every one verified by hashing it on every host listed

| die | plan | file sha256 | canonical sha256 | hosts verified |
|---|---|---|---|---|
| s81 | `plan_s81_formG2g_nonsvc_1203.json` | `33aebeb712b43bdd` | `f3a462667e89ea8a` | epyc7, epyc8, epyc9, epyc10, epyc13, intel2 |
| qwen_compute | `plan_roll_qwen_compute_r002t.json` | `7180415f8a947cf4` | `d9b9c500b408166c` | epyc8, epyc10, epyc13 |
| s81_head | `source_plan.json` (NF15f prep_r18w14a_int_1130) | `24ed59fea755d023` | `5182b9966cf4d981` | epyc8, epyc9, epyc10, epyc13 |
| qwen_kvsys | `plan_row_KV-AREA-C5.json` | `8357b39a47656d5b` | `96839e7504579764` | epyc7, epyc10, epyc13 |
| hbm | — | **recorded lost** | — | none |

The KV canonical sha confirms KV-PV-REBUILD's truncated `96839e7504579764`.

Two judgement calls, both flagged for the reviewer rather than shipped quietly:
- **KV is C5, the counted plan**, and the entry's note carries COORD's 12-16 ruling not to repoint kit_wave, so nobody
  "fixes" the launch/counter split by editing that file. `kit_wave.json` is untouched.
- **hbm is recorded `lost`** with `hosts: []` and only an 8-hex `sha256_prefix`. No fake 64-hex sha was padded in: the
  validator permits a missing sha **only** when `lost` is true, and rejects a prefix on a live entry. Omitting hbm would
  itself have been a vacuous pass.
- The one place this does **not** fail closed — a host holding none of the plans skipping the content checks — is stated
  in the test docstring for a reviewer to disagree with.

### Verification

- epyc8, where three of the plans really live: **37 passed, 7 skipped in 67 s**, reading, sha-verifying (file *and*
  canonical) and schema-validating the real 293 MB / 148 MB / 9.4 MB plans. The gate printed its size:
  `adopted_plans: 5 entries (1 lost), 3 readable on this host, 2 on other hosts, 4 verifiable somewhere`.
- The negative case was **run**, not merely written: with `OT_HOST=outgoing-giraffe` (claim to be epyc8 while the plans
  are not on that disk) the gate fails with *"adopted_plans.json lists this host (outgoing-giraffe) for
  .../source_plan.json, and the file is not here … this is the case that used to skip."*
- `test_the_form_that_went_stale_is_now_rejected` feeds the validator the exact four bare-string entries this PR replaces
  and asserts all four now fail.

### Scope and how it was built

Five files, all under `tools/die_plan/`. No plan file, no `kit_wave.json`, no `physical/` path — no collision with the
plan-provenance lane, which touches only the committed `.gz` blobs and its own note tools. The `committed` field (a
repo-relative `.json`/`.json.gz`) is supported and tested but left unset; pointing entries at committed blobs is strictly
better than a hosts list and is the follow-up once those land.

Built with git plumbing only — `hash-object`, `ls-tree`/`mktree` path by path up to the root tree, `commit-tree` — with no
checkout, no working-tree write, no branch switch and no full index, because this workstation was at 0-67 GB free and an
isolation worktree (a ~50 GB working tree) failed with ENOSPC. Nothing shared was written.

## 2026-12-16 ~06:30 PST KV-BAND-CENSUS: fleet mutation sweep, and the harness rules it produced

**Discipline notes: `~/coord/lanes/MUTATION-DISCIPLINE-1216.md`** — read rule 1 before you run any revert proof.

### Rule 1 is a hazard notice, not a style preference

**A REVERT-BASED PROOF IS DESTRUCTIVE TO UNCOMMITTED WORK. COMMIT FIRST, REVERT FROM THE COMMIT.**
`git checkout HEAD -- <sources>` does not revert "only the source for the test" — it discards every uncommitted
edit in those files. A lane ran that today with uncommitted work in the same files and destroyed it, recovering
only because its restore step **asserted its postcondition** instead of trusting the checkout. Roughly a dozen
lanes were told today to "prove it by reverting only the source files and re-running" without this warning; if you
were told that, you were told half of it. Safer than committing first: do not involve git in the restore path at
all — `cp` the file aside, restore from the copy, and `cmp` to prove it came back.

### The sweep

14 PRs, ~120 mutations, **21 inert guards across 10 of them**. Four came back fully guarded (#87, #92, #93, #94).
Blockers routed as PR comments with exact mutations and both counts: #82, #90, #88, #80, #85 — merge freeze on
#82, #85, #88, #80 pending pinned guards.

Worst finding: **#82's 4 h dead-unit hold set to 0 leaves all 126 tests green and reproduces the 12-16
DISK-EPYC10 deletion verbatim** (replayed in production config at the incident's own 29.2-minute gap: pristine
holds the kit, mutant deletes it). `OT_SWEEP_DEAD_UNIT_HOLD_S` is set nowhere in the tree except the module, the
test file, and **`conftest.py`, which forces it to `"0"` for the whole fleet test session** — a suite configured
not to test the thing.

Dominant patterns, each spanning several PRs: shipped constants never asserted at their shipped values (five PRs);
both ends of a feature tested while the join is a regex over `main`'s source text (six PRs); deletion guards pinned
against loosening but free to tighten (#82, #90); no multi-MACRO LEF fixture anywhere feeding the cut/OBS
predicates (#83, #85).

### Scope corrections, so nobody chases a problem that does not exist

- The multi-MACRO gap is specific to the **cut/OBS predicates**, not `tools/die_plan` as a whole:
  `test_clock_free_bays.py` has 4 `MACRO` declarations, `test_abstract_gapfill.py` 3, five more have 2.
- `cut_lint` is **new in #85 and absent from main**, so that defect is a PR bug, not shipped code.
- On main, merged `add_cut_obs` has the same scoping asymmetry (pins and `SIZE` from the first macro, `have` from
  the whole file) and `existing_cut_obs` demonstrably credits a sibling's rect — but **no end-to-end suppression
  case was demonstrated**, because `select_cuts` selected nothing in either arm. Filed as an observation for the
  `abstract_exact` owner, **not** as a shipped defect.
- CI is worse than reported: `.github/workflows/ci.yml` runs `tests/abi3`, `tests/qwen3`, `tests/sim` plus two
  guard scripts. **Every `tools/**` and `physical/**` test in the repo is unrun**, including every GUARDED row
  above — those verdicts hold only while a lane runs pytest by hand.

### Follow-ups opened (test-only, additive, no behaviour change)

- **#113** `die_plan: a shared multi-MACRO LEF fixture, and pin the OBS/pin scan scopes` — `lef_fixture.py` plus a
  test recording today's scopes (`non_pg_pin_rects` first-macro, `existing_cut_obs` whole-file). Scoping left
  unchanged; the probe is a one-command repro in both the body and the test docstring. Mutation-tested: 4 → 2F → 3F
  → 4, where the 3F row is the fixture's own vacuity guard.
- **#114** `adopted_plans: assert MIN_VERIFIABLE's shipped value on its own` — the constant was already pinned in
  both directions, but only via a line that reads as a restore check; a guard that survives by being misread is one
  refactor from gone. Now two tests fail by name instead of one.

### Harness defects found today: six, five caught by the harness rather than by a reviewer

Three non-applying mutations (publish-path lane), the `abstract_exact` anchor abort (this lane — the anchor occurs
at lines 510 *and* 608, the assertion fired, the suite stayed green at 27, and without it a green run would have
been filed as proof a working guard was inert), the fixture-vacuity case pre-empted in #113, and the destructive
revert. Also recorded in the notes from other lanes: **equal byte counts are not evidence of equal content** (two
logs at identical size, coincidentally truncated by a warning cap), and **a sweep that selects one record per key
cannot detect a duplicate** (`head -1` hid a double launch by construction).

### 2026-12-16 ~06:45 PST addendum: rules 1 and 3 refined, gc prohibition added

`~/coord/lanes/MUTATION-DISCIPLINE-1216.md` is now 200 lines. Three changes:

- **Rule 1 gains the fleet-wide prohibition: NEVER RUN `git gc --prune=now`, OR ANY PRUNE-FORCING GC.** It decides
  whether a destructive revert is recoverable. Verified in a throwaway repo rather than asserted: staged edits
  survive a `git checkout HEAD --` as an unreachable blob and come back intact via `git fsck --unreachable` +
  `git cat-file -p`; plain gc keeps them two weeks; `--prune=now` takes them to zero for every lane on the host at
  once. **Important refinement the test exposed: UNSTAGED work leaves no object at all and is not recoverable** --
  so the habit is `git add -A` before any destructive proof, not "fsck will save me". Proof script:
  `lanes/evidence/kvbandcensus-1216/verify_recovery.sh`.
- Rule 1 now cites **both** safe forms, since a lane holding one will not look for the other: the `cp`-aside form
  (protects one file) and `lanes/evidence/PUBLISH-PATH-TRUTH/red_proof_safe.sh` (copies the tree, reverts in the
  copy, and asserts the worktree unchanged with `git status --porcelain` as step 4 of the proof).
- **Rule 3 gains: ASSERT THE POSTCONDITION YOU MEAN, NOT THE STRICTEST ONE AVAILABLE, BECAUSE AN OVER-STRICT CHECK
  TRAINS YOU TO IGNORE IT.** A verifier that cries wolf gets dismissed, and the dismissal is what lets the real
  failure through -- worse than a missing check. The worked instance is this lane publishing these notes: a script
  verified five patched PR comments by `cmp` and reported five MISMATCHes that were all successful patches
  differing by one trailing newline GitHub appends.

Rule 7 now leads with the generalisation rather than the instance: **if the defect is "more than one of these", any
sampling upstream of the count makes the check incapable of finding it -- count first, then sample.** That applies
to every census run here.
