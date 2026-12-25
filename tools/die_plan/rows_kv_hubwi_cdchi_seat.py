#!/usr/bin/env python3
"""rows_kv_hubwi_cdchi_seat.py IN OUT REPORT : seat the host's cdc_hi core beside ingest_eng on kv3_hub_Wi (KVT-HUBWI 12-01).

Census of the C2 kit: cdc_hi (bottom right, 907,121) and ingest_eng (top left) are 1.9 mm apart on the host's widest interface
(u_hx rdata / rd, 514 bits).  The slot under ingest between cdc_pc and peer (x 224.64..362.88, y 889.92..1028.16) holds no
feed-through bit site, landing band or die clock reservation: only reader-start reset stages at x 233.46.  This row
  - moves host__qkd_hr_cdc_hi there.  Its core clock tap stays: moving the tap renumbers the type's landing reset relays
    (PRE LANDREMAP, bind EMIT rst_rl_367, measured in gate4), so the cdc_hi clock leg to the pin (about 0.8 mm) is left to CTS,
  - moves those reset stages to x 216.0 (the strip between cdc_pc and the seat),
  - adds one soft placement region under ingest for the queue-manager glue and the parent's elastic CDC stages.
Gate: this row alone fails PRE LANDREMAP / bind EMIT rst_rl_367 (the landing reset relays are renumbered around the moved core);
the READY form (gate6, plan 133e545d2e92, G0 0, PRE 0 new, bind 0, latency 0) is --row merge:<C2 plan>:<plan_seat_remapped.json>, the plan
this row makes after `landing_remap.py C2 PLAN OUT --types kv3_hub_Wi --root . --receipt R` ran on it (sha eab903bed586,
epyc13:/srv/opentallas-scratch2/claude/KVT-HUBWI/rows/plan_seat_remapped.json).
cdc_ci is NOT moved: every slot beside ingest overlaps 331 or more feed-through bit sites or the die clock tree reservation."""
import json
import sys

OLD, NEW = [907.2, 120.96], [224.64, 889.92]
SIZE = [138.24, 138.24]
STAGE_X = 216.0


def main():
    src, out, rep = sys.argv[1:4]
    raw = json.load(open(src))
    t = raw["partition_types"]["kv3_hub_Wi"]
    core = next(h for h in t["hard_cores"] if h["inst"] == "host__qkd_hr_cdc_hi")
    if core["origin_um"] != OLD or core["outline_um"] != SIZE:
        raise SystemExit(f"HUBWI-SEAT: cdc_hi is at {core['origin_um']} {core['outline_um']}, not {OLD} {SIZE}")
    core["origin_um"] = NEW
    moved = []
    for name, br in t["clock"]["landing_reader_start"]["branches"].items():
        for s in br["stages"]:
            x, y = s["xy_um"]
            if NEW[0] - 2 <= x <= NEW[0] + SIZE[0] + 2 and NEW[1] - 2 <= y <= NEW[1] + SIZE[1] + 2:
                s["xy_um"] = [STAGE_X, y]
                moved.append([name, s.get("raw_reset"), x, y, STAGE_X])
    if not moved:
        raise SystemExit("HUBWI-SEAT: no reader-start stage found in the seat (plan changed)")
    regions = t.setdefault("place_regions", [])
    if any(r["name"] == "hwi_qm_cdc" for r in regions):
        raise SystemExit("HUBWI-SEAT: region exists")
    regions.append({"name": "hwi_qm_cdc", "kind": "soft", "box_um": [30.24, 1041.12, 378.0, 1185.84], "util": 0.55,
                    "inst_re": r"u_host\.(u_kvhw_fp[rw]_(hx|ox)_|g_mu\.u_rank\.g_mu\.u_qm\.)",
                    "note": "KVT-HUBWI 12-01: queue-manager glue and parent CDC stages under ingest_eng, above cdc_pc / cdc_hi"})
    t["note"] = t.get("note", "") + " | KVT-HUBWI 12-01: cdc_hi seated under ingest_eng; reader-start stages to x 216; region hwi_qm_cdc"
    json.dump(raw, open(out, "w"), separators=(",", ":"))
    open(out, "a").write("\n")
    json.dump({"row": "hubwi_cdchi_seat", "core": [OLD, NEW], "stages_moved": moved,
               "types": ["kv3_hub_Wi"]}, open(rep, "w"))
    print("HUBWI_SEAT cdc_hi", OLD, "->", NEW, "stages", len(moved))


if __name__ == "__main__":
    main()
