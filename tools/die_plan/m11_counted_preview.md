# Review a Stage 1 M11 arm promotion

The preview supports a single original full M11 arm with a binding and no recorded database. It rejects provisional rows, duplicates, historical supersessions, waivers and other layouts. Run from an isolated checkout against trusted snapshots of the hub exceptions and Stage 1 tally. Kit paths must be absolute. Both kits must be on the specified host.

    python3 tools/die_plan/m11_counted_preview.py \
      --ledger "$EXCEPTIONS" --tally "$TALLY" --unit "$UNIT" \
      --host "$HOST" --kit "$KIT" --m9-kit "$KIT9" \
      --m9-fail-cite "$KIT9/run/logs/asap7/dp_$UNIT/base/5_1_grt.log:$LINE" \
      --coord-ref "$ORIGINAL_COORD_REF"

If the M11 kit moved to another host at the same absolute path, add
`--original-host OLD_HOST`. This relaxes only the host prefix of the
M11 log citations during the exact replay comparison. The preview retains
the original evidence.

The tool binds the tally record to the exact Stage 1 JSON bytes and routed
database, checks for GRT-only M9 resume with CTS reuse, verifies that
stage 1–4 result files predate or match the resume, and reruns the arm
builder with its original ticket. The kit filesystem and timestamps are
trusted to the same extent as the existing M11 checker. SSH checks are
sequential and do not provide an atomic snapshot. Use settled inputs.

On success stdout contains a zero-context unified diff. Stderr identifies
the ledger digest. The proposed append would grant a counted exception
for this die, unit and 12-digit database prefix. It would also retire
the arm for subsequent jobs because ot_m12_hold considers the last row.
The coordinator should decide whether the arm must remain available
before considering a promotion. No DRC or timing mark changes.

There is no write mode. Revalidate all inputs and the exact dry diff
before independent coordinator review. A separately approved guarded
writer is required for any ledger update. Never apply this diff directly.
