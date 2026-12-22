#!/usr/bin/env python3
"""DIE-HEAD 12-22: build / verify the counted_db proof of reset_start_raw_exports rows from a dump of the COUNTED databases.
  counted_reset_rows.py PLAN.json ROWS_DIR SHA_DIR [--maps BM_DIR] [--stand-in TYPE].. [--out NEW_PLAN.json]      build (prints every row; exit 1 if any row has no proof)
  counted_reset_rows.py --verify PLAN.json ROWS_DIR SHA_DIR --maps BM_DIR                  recompute every proof of the plan, exit 1 on any difference; --maps is REQUIRED here (exit 2 without)
ROWS_DIR/rows<N>_<type>.json (highest N wins): per type one record per plan row: {port, instance, net, xy_um, existing_port, bterm, chain, cells, near}
  (cells = [{inst, xy}] of the relay in the counted database; chain = [{net, inst, xy}] from the exported port back through buffers/inverters)
SHA_DIR/<type>/odb.sha256: sha256 of the counted database the dump was taken from; with --maps it must equal the block-metal map's odb_sha256 of the type.
A row gets counted_db only when the database port exists, its chain ends in a cell of the row's own relay, and the nearest cell of that relay is within
landing_contract.COUNTED_ROW_MAX_UM of the row.  Every other row is listed by name with the reason.  No blanket rule.  Exit code: 0 only when every
row of every type with exports has a proof (build) / every proof equals the recomputed one (verify); a missing dump or sha is exit 1."""
import glob
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import landing_contract as LC  # noqa: E402


def proof_for(rec, sha, tn=None):
    """-> (proof, None) | (None, why)"""
    if not rec.get("bterm"):
        return None, f"port {rec.get('existing_port') or rec['port']} not found in the counted database"
    chain = rec.get("chain") or []
    end = chain[-1].get("inst", "") if chain else ""
    db_inst = end.split("/")[0] if "/" in end else ""
    if not db_inst.startswith("u_rrl_"):
        return None, f"the port is driven by {end or '(no single driver)'} in the counted database, not by a relay"
    x, y = rec["xy_um"]
    best = min((c for c in rec["cells"] if c["inst"].startswith(db_inst + "/")), key=lambda c: abs(c["xy"][0] - x) + abs(c["xy"][1] - y), default=None)
    if best is None:
        return None, f"the database relay {db_inst} that drives the port has no cell in the dump"
    d = abs(best["xy"][0] - x) + abs(best["xy"][1] - y)
    p = dict(odb_sha256=sha, db_port=rec.get("existing_port") or rec["port"], db_instance=db_inst, relay_cell=best["inst"],
             cell_xy_um=[round(best["xy"][0], 4), round(best["xy"][1], 4)], chain=[[c["net"], c.get("inst", "")] for c in chain],
             chain_end=end, distance_um=round(d, 3))
    row = dict(instance=rec["instance"], port=rec["port"], existing_port=rec.get("existing_port"), xy_um=rec["xy_um"], counted_db=p)
    ok, why = LC.counted_row_confirmed(row, tn, {tn: sha})
    return (p, None) if ok else (None, why)


def _shas(sha_dir, maps, tn):
    f = Path(sha_dir) / tn / "odb.sha256"
    if not f.exists():
        return None, "no odb.sha256"
    sha = f.read_text().split()[0]
    if maps:
        import block_metal as BM
        m = BM.find_map(maps, tn)
        if m is None:
            return None, f"no block-metal map for {tn} in {maps}: the sha has no independent source"
        if BM.load_map(m)["odb_sha256"] != sha:
            return None, f"dump sha {sha[:12]} != block-metal map {BM.load_map(m)['odb_sha256'][:12]}"
    return sha, None


def run(plan, rows_dir, sha_dir, maps=None, verify=False, stand_ins=()):
    """-> (n_ok, n_bad, max_distance, lines); mutates plan rows (build) or compares (verify)"""
    n_ok = n_bad = 0
    maxd = 0.0
    lines = []
    for tn, t in sorted(plan["partition_types"].items()):
        rows = t.get("reset_start_raw_exports") or []
        if not rows:
            continue
        if tn in stand_ins:
            lines.append(f"STAND-IN {tn}: {len(rows)} rows not proved (named stand-in, no counted database)")
            continue
        files = sorted(glob.glob(f"{rows_dir}/rows[0-9]_{tn}.json"))     # rows3 (latest dump format) wins over rows2
        sha, why = _shas(sha_dir, maps, tn) if files else (None, "no counted-database dump")
        if not files or sha is None:
            lines.append(f"NOPROOF {tn}: {why}")
            n_bad += len(rows)
            continue
        by = {(r["port"], r["instance"]): r for r in json.load(open(files[-1]))}
        for row in rows:
            rec = by.get((row["port"], row["instance"]))
            p, why = (None, "row not in the dump") if rec is None else proof_for(rec, sha, tn)
            if p is None:
                lines.append(f"NOPROOF {tn}.{row['port']} {row['instance']} {row['net']} xy {row['xy_um']}: {why}")
                n_bad += 1
            elif verify:
                if row.get("counted_db") != p:
                    lines.append(f"DIFFERENT {tn}.{row['port']} {row['instance']}: the plan's counted_db is not the recomputed proof")
                    n_bad += 1
                else:
                    n_ok += 1
                    maxd = max(maxd, p["distance_um"])
            else:
                row["counted_db"] = p
                n_ok += 1
                maxd = max(maxd, p["distance_um"])
                lines.append(f"PROOF {tn}.{row['port']} {row['instance']} cell {p['relay_cell']} dist {p['distance_um']} sha {sha[:12]}")
    return n_ok, n_bad, maxd, lines


def main(argv):
    argv = list(argv)
    out = maps = None
    verify = "--verify" in argv
    if verify:
        argv.remove("--verify")
    stand_ins = []
    while "--stand-in" in argv:
        i = argv.index("--stand-in")
        stand_ins.append(argv[i + 1])
        del argv[i:i + 2]
    for flag in ("--out", "--maps"):
        if flag in argv:
            i = argv.index(flag)
            val = argv[i + 1]
            del argv[i:i + 2]
            if flag == "--out":
                out = val
            else:
                maps = val
    plan_path, rows_dir, sha_dir = argv[1:4]
    if verify and not maps:
        print("REFUSED: --verify needs --maps BM_DIR (the sha of the counted database must come from a source other than the dump's own sidecar)")
        return 2
    plan = json.load(open(plan_path))
    n_ok, n_bad, maxd, lines = run(plan, rows_dir, sha_dir, maps, verify, stand_ins)
    print("\n".join(lines))
    print(f"rows with proof {n_ok}, without {n_bad}, largest proved distance {maxd} um (limit {LC.COUNTED_ROW_MAX_UM})")
    if out and not verify:
        json.dump(plan, open(out, "w"), indent=1)
    return 1 if n_bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
