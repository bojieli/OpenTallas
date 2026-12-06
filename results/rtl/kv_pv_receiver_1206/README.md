# KV PV receiver alignment, 2026-12-06

The candidate uses shared V delay taps, a narrow ASTK read-request fork, a one-edge join correction where needed, and retimed result-trunk controls. The bound E and V arithmetic formats are preserved. The clock is 833 ps.

## Bind identity and measured scope

The live base is `REFLOOR-KV/gate4/bind` on epyc10, plan SHA-256 `5974a7f6a57773dd911f1169c9432520e3086d03ce51831f7c45f1ce25f75971`. The m4 reference is `KV-DIEPLAN/merge4/m4/bind`, plan SHA-256 `4357ce824925bc68f20eb7413f08abc304dce06257f867dd3e7fcb641c7ca093`. All scratch paths are under `/srv/opentallas-scratch2/claude`. The results below are cycle-accurate RTL simulation with an ideal clock. Routed extraction and physical sign-off are pending.

| Proof | Live base | Negative controls |
|---|---|---|
| V, all 512 banks | 32,768 exact 128-bit halfwords over 1,024 halves | Original local early, local late and crossing strip taps corrupt 2,048, 128 and 22,912 affected halfwords, respectively |
| V, emitted controller and count-aligned landing cone at boot FIA 226 | 32/32 exact at context 1,024, no landing or controller faults | Original and one-stage-short taps each corrupt 32/32 |
| E, production Vports, eight ASTK owners per stack, EP RTL and mapped SRAM models | 65,536/65,536 exact 16-bit words and corresponding address and valid tags across 1,024 E halves | Old ASTK launch corrupts 65,536/65,536. A one-edge EN0 tap mutation corrupts all 4,096 affected words and preserves all 61,440 others |
| Production join arithmetic | All four tagged 512-bit results at each of 64 joins exact | Omitting the corrective go edge corrupts four results in each of the two affected profiles, covering 15 joins |
| Join and result-trunk transport | 64/64 exact beat, epoch and payload tuples per pair, both first header edges 415 | One edge added to a non-head select leaves 62/64 legal beats per pair |

E replay drives legal tagged requests and uses the four production-width ASTK stacks. It initializes the EP SRAMs through the actual write interface and compares each returned word at the corrected V take phase. A separate four-state EN replay matched all 16,384 words and reproduced the same negative controls. V transport, E transport, join arithmetic and the result trunk are separate compositional fixtures.

The trunk replay starts with tagged held join outputs and a common synthetic controller command launch at edge 60. The original per-pair reference header edges are 193 and 192, so the repaired edge 415 is +222/+223. All 1,068 header-to-finalizer bound bits take seven edges, common first finalizer edge 422 in that fixture. m4 starts at header edge 421 (+228/+229) and produces 64/64 exact tuples per pair. The conservative compiler input uses the larger per-pair shift. This receipt is tied to the evidence's launch boundary.

## Row and compiler handoff

- `base-v-r8-extra.json.gz` contains 68 signed local INNER members and 812 crossing fragments. Append after the existing V landing table. `tools/die_plan/kv_pv_shared_v.py` derives the rows and can check a fresh bind with `--verify`. This verifier accounts for the original command-strip offset.
- The `base-e-rows.json.gz` and `m4-e-rows.json.gz` handoffs give the constituent source and sink bits for all 16 ASTK read heads, the exact address packing and replacement sources, and all 1,024 E receiver phases. Branch each incoming Vport request before its V-only wait into `qkd_pv_er_request` in the same partition. Re-source only the named ASTK read valid and address consumers from that branch, preserving their existing bound cycle depth and adding the listed narrow `e_wait`. Keep the original Vport output tag for the PV controller and every other existing consumer. The fixed local V request delay is 24 edges on base and 25 on m4. The common PV launch moves +99/+104, so the take moves +123/+129. Under this conservative policy, each ASTK read occurs at or after its old absolute launch edge.
- `base-join-trunk-rows.json.gz` maps the retained-sum join, flag, and trunk intervals to the 29 existing types. Replace 18 exact sink rows and insert 168. Nine rows exceed 16 stages. The branch's scoped relay schema permits these explicit PV result-header and injector sink rows up to 255 and keeps the ordinary 16-stage cap. Allocate their physical sites and check reach before any release application. No held join payload adds a wide delay line. The flag return target is 181 total edges from controller command, including the corresponding join command flight.
- Recompile the PV and attention calendar from a fresh source-pinned receipt and the common result edge. The branch's compile receipt records the R17 parameter overrides and the native pair environment. Use the exact hub leaf aliases and apply steps in `calendar-handoff.md`. The controller first-input ages are effectively 250 base and 257 m4, via the static FIA bias and the original boot byte. The retimed V path is 24/25 edges longer. The runtime calendar retains its bound D_RL of 206/212 and prices the V delay separately from its PV_START and result offsets. The controller uses TRUNK_D 90 and FLAG_D 91, which passed its production feedback check at effective FIA 250 and 257. A one-cycle late feedback mutant faulted. The release pair image and finalizer phase must come from the combined rebind.

## Cost model

On the live base, the row census prices 206,336 V register bits, 16,666 narrow request and launch bits, 281 join and flag bits, and 35,328 result-trunk bits. Total **258,611 additional register bits ESTIMATE**, before physical tail copies or synthesis optimizations. At 0.2916 µm² per DFFHQNx1 RVT cell, this is **0.0754 mm² ESTIMATE** of flop cell area. The 1.2–1.4M-flop pad baseline implies 0.350–0.408 mm² at the same price, so the reduction is 78–82%. The area figure excludes clocking, routing, and changes to the placed outline. The cell reference is `results/uarch/dsrom_I66_capture_cells_20261002/inputs/cell_LEF.json`.

The native base compile produced T=293,439 edges, H=1,467,195 edges, and base service pad 483 with compiled SERVICE_END 2,148. The m4 compile also produced T=293,439, service pad 497 and SERVICE_END 2,160. The resulting **4,089.4 tok/s ESTIMATE** uses the project's nominal 1.2 GHz pricing convention. At exactly 833 ps the same compiled period is 4,091.1 tok/s. The existing layer floor absorbs the larger service window in the compiler. A separate Verilator 5.050 comparison checked the complete 176-bit hardware calendar at all 8,192 contexts for each bind and rejected a one-cycle PV_START mutation on every context. Before using output from the source-pinned compile, apply the native r17 calendar binding and repeat the linked boot and finalizer schedule checks.

No release die plan, count, hold, kit-wave entry, or pair image was applied. Full linked boot, the m5-only application, equivalence and routed qualification remain open.

## Replaying the E receiver proof

Run through the fleet admission tool on epyc10 with the base bind tree and a new durable output directory. Unpack the matching E JSON, then use the fleet Verilator 5.050 build.

```bash
gzip -dc results/rtl/kv_pv_receiver_1206/base-e-rows.json.gz > "$ROWS"
python3 rtl/test/kv_pv_early_e/replay_early_e.py "$ROWS" "$BASE_TREE" "$OUT" --sim verilator --jobs 8
```

The live-base four-stack proof ran as `oth-ubuntu-3841-1796547759` on epyc10. Its source digest manifest is included. The four-state EN proof ran as `oth-ubuntu-4126106-1796547644`. The two full native compiles and their source digests are in the evidence directory on the branch and under `CODEX3-KVPVFIX/compile` on epyc10.
