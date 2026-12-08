#!/usr/bin/env python3
"""rows_kv_rebin.py IN OUT REPORT --from POSTSTRETCH.json [--halo-um 60]      (KV-AREA-C1 2026-12-08; run AFTER every geometry row,
BEFORE rows_start_settle)
clock.sink_bins_file = placed register inventory [x, y, n] in the type frame, an external file no geometry row moves.  For every type
whose hard cores / contents sit elsewhere than in POSTSTRETCH (the plan the geometry rows started from, bins already stretched), a
bin within --halo-um of a moved body's OLD box moves with the nearest such body (rigid); other bins stay.  A new bins file is written
beside the plan (sink_bins_kvarea/<type>__rebin.json) and the type points at it.  An ESTIMATE: re-tiled types need bins regenerated
from their first placed example (taps.py bins <odb dump>).
Importable: core_move_map(t_old, t_new, halo) -> point map; map_bins(types, {type: point map}, plan_path, root, suffix)."""
import argparse, json, os, sys
from pathlib import Path

OUT_REL = Path("physical/die_plan/qwen_kvsys/plan_of_record/sink_bins_kvarea")


def bodies(t):
    out = {}
    for key in ("hard_cores", "contents"):
        for c in t.get(key) or []:
            o, s = c.get("origin_um"), c.get("outline_um")
            if c.get("inst") and isinstance(o, list) and isinstance(s, list):
                out[(key, c["inst"])] = (o[0], o[1], o[0] + s[0], o[1] + s[1])
    return out


def core_move_map(t_old, t_new, halo=60.0):
    """-> (point map, number of moved bodies)"""
    a, b = bodies(t_old), bodies(t_new)
    moved = [(box, (b[k][0] - box[0], b[k][1] - box[1])) for k, box in a.items()
             if k in b and (abs(b[k][0] - box[0]) > 1e-3 or abs(b[k][1] - box[1]) > 1e-3)]
    still = [box for k, box in a.items() if k in b and (abs(b[k][0] - box[0]) <= 1e-3 and abs(b[k][1] - box[1]) <= 1e-3)]

    def dist(p, r):
        return max(r[0] - p[0], 0.0, p[0] - r[2]) + max(r[1] - p[1], 0.0, p[1] - r[3])

    def f(p):
        best = min(((dist(p, box), d) for box, d in moved), default=(None, None), key=lambda z: z[0])
        if best[0] is None or best[0] > halo or any(dist(p, r) < best[0] for r in still):
            return [p[0], p[1]]
        W, H = t_new["outline_um"]
        return [min(max(p[0] + best[1][0], 0.0), W), min(max(p[1] + best[1][1], 0.0), H)]
    return f, len(moved)


def map_bins(types, maps, plan_path, root, suffix="rebin"):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import taps
    done = {}
    for tn in sorted(maps):
        f = (types[tn].get("clock") or {}).get("sink_bins_file")
        if not f:
            continue
        doc = json.loads(taps.input_path(f, Path(plan_path).parent if plan_path else None).read_text())
        rows, n = [], 0
        for r in doc["bins"]:
            q = [round(v, 4) for v in maps[tn]([float(r[0]), float(r[1])])[:2]]
            n += abs(q[0] - r[0]) > 1e-3 or abs(q[1] - r[1]) > 1e-3
            rows.append(q + list(r[2:]))
        if not n:
            continue
        doc["bins"], doc["moved_from"] = rows, str(f)
        dst = Path(root or Path.cwd()) / OUT_REL / ("%s__%s.json" % (tn, suffix))
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(json.dumps(doc, separators=(",", ":")) + "\n")
        types[tn]["clock"]["sink_bins_file"] = str(OUT_REL / dst.name)
        done[tn] = n
    return done


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan_in"); ap.add_argument("plan_out"); ap.add_argument("report")
    ap.add_argument("--from", dest="ref", required=True)
    ap.add_argument("--halo-um", type=float, default=60.0)
    a = ap.parse_args(argv)
    raw, ref = json.loads(Path(a.plan_in).read_text()), json.loads(Path(a.ref).read_text())
    maps, moved = {}, {}
    for tn, t in raw["partition_types"].items():
        old = ref["partition_types"].get(tn)
        if old is None:
            continue
        f, n = core_move_map(old, t, a.halo_um)
        if n:
            maps[tn], moved[tn] = f, n
    done = map_bins(raw["partition_types"], maps, a.plan_in, os.environ.get("OT_REPO_ROOT"))
    rep = dict(types_with_moved_bodies=moved, bins_moved=done,
               moved_without_bins=sorted(set(moved) - {t for t in moved if (raw["partition_types"][t].get("clock") or {}).get("sink_bins_file")}),
               tap_types=sorted(done), intended_drops=[], violations=[])
    Path(a.plan_out).write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print("KV_REBIN types with moved bodies", len(moved), "bins files rewritten", len(done), "bins moved", sum(done.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
