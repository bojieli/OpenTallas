# S81 t74 geometry and replay

Run the following commands against the private source plan and RTL. OUT is a lane-owned scratch directory. Each command writes the full plan for normal kit generation and a small JSON report with the selected type, movements, bit counts and input provenance. The native row adds zero cycles and requests report-only stage balance for that type.

```sh
python3 tools/die_plan/leaf_b0gap.py "$KIT/kit_plan.json" "$OUT/t74.json" "$OUT/t74_report.json" --type t74 --kit "$KIT" --root "$SOURCE"
python3 tools/die_plan/leaf_b0gap.py "$KIT/kit_plan.json" "$OUT/t10.json" "$OUT/t10_report.json" --type t10 --bound-rtl "$BIND/rtl/s81p_ot_s81sl_leaf__t10.sv" --root "$SOURCE"
```

The first invocation imports measured macro movements and south-face flop-site intent and reruns native per-type legalization. The second derives the macro court and packed stages from the target leaf's topology, its own generated face pins and its VS data/control/valid connections. Explicit independently traced VS input indices may be supplied with `--vs-bits FILE.json` for RTL whose aliases the parser cannot prove. Reports for both commands are included. Their physical results are static. The exact six-file court2-to-b0gap kit replay and its input and output hashes are in `kit_replay.json`. Route metrics belong to the exact kit and ODB.
