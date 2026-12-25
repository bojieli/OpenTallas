# KV landing reset and east ingress trials at 833 ps

The reset reports cover 208 origin and forwarded START branches across 12 types. The longest static source or copy hop was 399.931 µm. The CLI with a prior plan also checked 46 registered START sources on the widened HGI v3 tree. The reports retain each site's prior source, solved replacement, and Manhattan hop in µm.

The cast from 11 reset levels to 10 removed the old depth-10 wire relays. The solver uses the full root and registered cell sequence, including the terminal tap when it implements the same release equation. Run the row with the widened plan, the original event base and the corresponding physical sidecar.

```sh
python3 tools/die_plan/rows_kv_solved_landing.py widened.json result.json report.json \
  --base plan_row_REFLOOR-KV.json --sidecar sidecar_kvdie_row6_1201.json \
  --types 'kv3_hgi.*|kv3_pv_v8e'
```

The east band trial is a static reservation from the native ring allocator. It covers the HGI west feedthrough input and the neighboring PV turnaround input on each half. The west-to-east HGI trial has eight stations and each PV turnaround has four. The bound placement and routing checks have separate receipts.

## East candidate replay

The candidate passes the static abutment, face capacity, signal layer and lane latency checks at 833 ps. Both tN lanes and their 32-bit eN companions have a 26-cycle planned age, up from nine. The longest tN register hop in either mirror is 319.720 µm. The two new clock landing crossings add five cycles and the twelve feedthrough stations add twelve. The two deltas below reproduce the exact plan and clock sidecar, including the existing plan’s widened HGI and PV types. Each delta was decoded and compared byte for byte.

```sh
zstd -dc --long=27 --patch-from=plan_row_REFLOOR-KV.json replay/plan.zst > east_repriced.json
zstd -dc --long=27 --patch-from=sidecar_kvdie_row6_1201.json replay/side.zst > east_solved_side.json
```

| File | Sealed input SHA-256 | Replayed output SHA-256 |
|---|---|---|
| Plan | 5974a7f6a57773dd911f1169c9432520e3086d03ce51831f7c45f1ce25f75971 | 401e506ff19331011b1255777f3ff4b13964f4c3ac77195ea1e2ab52d29a30d5 |
| Clock sidecar | 4594f1de1aed883d7c9b0688cd5bd27a202aedd912282bcfa3a95feca2f8b0a3 | ab9f4ca6ad8eeab77907d2c46c7fa01cad2341e2006a8d0576a57d13112afa84 |

The plan names the included PV sink-bin file under `/dev/shm/CODEX-P/`. Use a private mount there, or update that one file reference when replaying elsewhere. The transport record and R8 tables depend on the bound design and must accompany a full bind.

The serialized candidate contains the reset-row edits for every selected type. The sidecar-aware infrastructure check enumerated 10,877 pins and 7,704 clock/control edges, with zero errors and a 389.152 µm maximum hop. The reconstructed START tree has 333 stage nets and zero open uses.

The returned tN ports on both HGI copies match all 1,560 routed east-strip LEF pin rectangles by bit, side, layer and track coordinate, including epoch. SHA-256 of the measured strip LEF was cfd4aaf7dd5fa846ad33c2b500d3c50196a9862a922426a7ba227dbc32004e58. The M4 pin plan has two 780-pin segments at 1175.208–1324.968 and 1325.352–1475.112 µm. Whole-die face capacity and signal-layer checks found zero errors.

The native landing constructor requires one six-bit count strap for the added ft30 input on each of HGI, PV, and mirrored PV. These declarations come from the count-aligned table. The west-ingress control retains its own strict-bind and as-built latency receipt.

The exact east-plan bind uses the four R8 tables in `replay/r8_replay/manifest.json`. For each record, verify the original sealed R6 file against `base`; where a patch is listed, decode with `zstd -dc --long=27 --patch-from=BASE PATCH >OUTPUT`. Verify the resulting file against `result`. Both decoded files were compared byte-for-byte with the native bind inputs. The native refresh changed 12 of 5,956 entries on L408, L411, L472 and L475 (three per lane), preserving the full member set. The separate PV table includes inherited D2 changes. Use `pair_image_txdp.json` at the as-built transport input location. It carries the compiled D2 transport constants at 833 ps. A full pair programme remains pending.

## East-return row for the merged strip plan

The merged strip plan c4831ba76411 and the original east experiment share the same first strip row output, e28641ce4758. The guarded east row modifies the HGI and two PV turnarounds for L411 and L475, and reprices their companions L408 and L472. It consists of 103 native plan patch operations and 46 landing-sidecar operations. It replayed on the merged plan and on KV-INTEG's subsequent plan_rc1 reset repair. The latter replay preserved every type's reset branch and origin selector. The sidecar's old west rectangle had already moved 112.32 µm in the merged strip plan. The east row checks that preimage and uses the routed-strip rectangle in the plan and sidecar.

Use the script row in the integrator's private gate fork, with the patch directory from this branch. The gate's normal R8 and strict bind must regenerate and check their tables against the result. The row takes the sidecar path from the as-built record.

```sh
python3 -IB tools/die_plan/rows_kv_east_return.py INPUT OUTPUT REPORT \
  --asbuilt physical/die_plan/qwen_kvsys/plan_of_record/asbuilt_C3_ROW6.json \
  --patches results/physical/codex_p_1205/east_row
```

The m2 strip row also corrected the west-frame positions of the HGI collector's six existing local sources. For that revision, append `--side-patch results/physical/codex_p_1205/east_row/side_m2.json`. It changes the tN slot, adds ft30, and retains the corrected geometry on the other five sources. This 48-operation sidecar patch replayed on the m2 strip sidecar. Source geometry remains guarded by the existing values on the affected tN entry.

The full east row replayed on normalized m2 plan 4357ce824925 with corrected sidecar 23cec4ebb57b. The output plan is 9d2193ad26e9 and its sidecar is 2909c7885580. This replay checks row composition. The single integrator owns the combined bind and LAT.

For the reset corridors on that same m2 input, `rows_kv_solved_landing.py --keep-origin` checks each existing terminal against the active ring origin and reconstructs the copied branches from its actual D chain. Use the normalized plan, its corrected sidecar and the type regex `kv3_hgi.*`. This mode preserves the explicit origin selector or the existing default. The separate reset-only output passed the native literal-branch checks on 11 HGI types. It contains 205 branches and 824 stages, with a maximum static hop of 404.228 µm. The two output plan hashes and their independent scopes are in `east_row/m2_measurements.json`.
