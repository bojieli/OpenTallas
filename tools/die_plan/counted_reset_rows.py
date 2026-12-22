#!/usr/bin/env python3
"""DIE-HEAD 12-22: build the counted_db proof of reset_start_raw_exports rows from a dump of the COUNTED databases.
  counted_reset_rows.py PLAN.json ROWS_DIR SHA_DIR [--out NEW_PLAN.json]
ROWS_DIR/rows<N>_<type>.json (highest N wins): per type, one record per plan row: {port, instance, net, xy_um, existing_port, bterm, chain, cells}
  (cells = [{inst, xy}] of the relay in the counted database; chain = [{net, inst, xy}] from the exported port back through buffers/inverters)
SHA_DIR/<type>/odb.sha256: sha256 of the counted database the dump was taken from.
A row gets counted_db only when the database port exists, its chain ends in a cell of the row's own relay, and the nearest cell of that relay is within
landing_contract.COUNTED_ROW_MAX_UM of the row.  Every other row is listed by name with the reason and is left untouched.  No blanket rule.
Prints one line per row; with --out writes the plan with the proofs added (the input is never modified)."""
import glob
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_contract as LC  # noqa: E402


def proof_for(rec, sha):
    """-> (proof, None) | (None, why)"""
    if not rec.get("bterm"):
        return None, f"port {rec.get('existing_port') or rec['port']} not found in the counted database"
    chain = rec.get("chain") or []
    end = chain[-1].get("inst", "") if chain else ""
    if not end.startswith(rec["instance"] + "/"):
        near = [n for n, _ in rec.get("near", [])[:1]]
        return None, (f"the port is driven by {end.split('/')[0] or '(no single driver)'} in the counted database, not by relay "
                      f"{rec['instance']}" + (f" (nearest relay to the row: {near[0]})" if near else ""))
    x, y = rec["xy_um"]
    best = min(rec["cells"], key=lambda c: abs(c["xy"][0] - x) + abs(c["xy"][1] - y), default=None)
    if best is None:
        return None, f"relay {rec['instance']} has no cell in the counted database (renamed)"
    d = abs(best["xy"][0] - x) + abs(best["xy"][1] - y)
    p = dict(odb_sha256=sha, db_port=rec.get("existing_port") or rec["port"], relay_cell=best["inst"],
             cell_xy_um=[round(best["xy"][0], 4), round(best["xy"][1], 4)], chain_end=end, distance_um=round(d, 3))
    row = dict(instance=rec["instance"], port=rec["port"], existing_port=rec.get("existing_port"), xy_um=rec["xy_um"], counted_db=p)
    ok, why = LC.counted_row_confirmed(row)
    return (p, None) if ok else (None, why)


def main(argv):
    out = None
    if "--out" in argv:
        i = argv.index("--out"); out = argv[i + 1]; del argv[i:i + 2]
    plan_path, rows_dir, sha_dir = argv[1:4]
    plan = json.load(open(plan_path)); n_ok = n_bad = 0
    for tn, t in sorted(plan["partition_types"].items()):
        rows = t.get("reset_start_raw_exports") or []
        if not rows:
            continue
        files = sorted(glob.glob(f"{rows_dir}/rows[0-9]_{tn}.json"))     # rows3 (latest dump format) wins over rows2
        shaf = Path(sha_dir) / tn / "odb.sha256"
        if not files or not shaf.exists():
            print(f"NOPROOF {tn}: no counted-database dump" if not files else f"NOPROOF {tn}: no odb.sha256"); n_bad += len(rows); continue
        recs = json.load(open(files[-1])); sha = shaf.read_text().split()[0]
        by = {(r["port"], r["instance"]): r for r in recs}
        for row in rows:
            rec = by.get((row["port"], row["instance"]))
            if rec is None:
                print(f"NOPROOF {tn}.{row['port']} {row['instance']}: row not in the dump"); n_bad += 1; continue
            p, why = proof_for(rec, sha)
            if p is None:
                print(f"NOPROOF {tn}.{row['port']} {row['instance']} {row['net']} xy {row['xy_um']}: {why}"); n_bad += 1
            else:
                row["counted_db"] = p; n_ok += 1
                print(f"PROOF {tn}.{row['port']} {row['instance']} cell {p['relay_cell']} dist {p['distance_um']} sha {sha[:12]}")
    print(f"rows with proof {n_ok}, without {n_bad}")
    if out:
        json.dump(plan, open(out, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
