# KV landing reset and east ingress trials at 833 ps

The reset reports cover 208 origin and forwarded START branches across 12 types. The longest static source or copy hop was 399.931 µm. The CLI with a prior plan also checked 46 registered START sources on the widened HGI v3 tree. The reports retain each site's prior source, solved replacement, and Manhattan hop in µm.

The cast from 11 reset levels to 10 removed the old depth-10 wire relays. The solver uses the full root and registered cell sequence, including the terminal tap when it implements the same release equation. Run the row with the widened plan, the original event base and the corresponding physical sidecar.

```sh
python3 tools/die_plan/rows_kv_solved_landing.py widened.json result.json report.json \
  --base plan_row_REFLOOR-KV.json --sidecar sidecar_kvdie_row6_1201.json \
  --types 'kv3_hgi.*|kv3_pv_v8e'
```

The east band trial is a static reservation from the native ring allocator. It covers the HGI west feedthrough input and the neighboring PV turnaround input on each half. The west-to-east HGI trial has eight stations and each PV turnaround has four. The bound placement and routing checks have separate receipts.
