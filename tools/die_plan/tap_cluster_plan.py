"""Standalone S81 svc_lo T3 placement study. Does not edit a plan or a kit."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import tempfile

import numpy as np

FILES = ("taps.tsv", "sinks.tsv", "boxes.tsv", "pins.tsv", "pg.tsv", "loads.tsv")
DIE = (1512000, 2980800)
SHA = re.compile("[0-9a-f]{64}")


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(path, width):
    with path.open() as stream:
        for line in stream:
            row = line.rstrip("\n").split("\t")
            require(
                len(row) == width and all(s.strip() == s and s for s in row),
                f"bad row in {path.name}",
            )
            yield row


def nearest(p, q):
    # First minimum in the same port order as the native nearest pass.
    return np.concatenate(
        [
            np.abs(p[i : i + 512, None] - q).sum(2).argmin(1)
            for i in range(0, len(p), 512)
        ]
    )


def rectangles(items):
    r = np.array(items, dtype=np.int64)
    require(
        len(r) > 0
        and r.shape[1] == 4
        and np.all(r[:, 2:] > r[:, :2])
        and np.all((r >= -100000) & (r < 4000000)),
        "bad or missing rectangles",
    )
    return r


def read_snapshot(folder):
    meta = json.loads((folder / "snapshot.json").read_text())
    require(
        meta["type"] == "svc_lo_dsdv_svc_rs__t3"
        and meta["dbu_per_um"] == 1000
        and meta["die_nm"] == [0, 0, *DIE],
        "unsupported profile",
    )
    for item in ("odb_sha256", "liberty_manifest_sha256", "openroad_sha256"):
        require(
            isinstance(meta[item], str) and SHA.fullmatch(meta[item]),
            "missing input provenance",
        )
    require(
        meta["sha256"] == {f: digest(folder / f) for f in FILES},
        "snapshot files changed",
    )
    taps = list(rows(folder / "taps.tsv", 3))
    names = np.array([r[0] for r in taps])
    require(
        len(names) == 295
        and len(set(names)) == 295
        and "clk" in names
        and all(re.fullmatch(r"clk(?:_t[0-9]+)?", name) for name in names),
        "invalid tap names",
    )
    t = np.array([r[1:] for r in taps], dtype=np.int64)
    require(
        np.all((t >= 0) & (t < DIE)) and np.all((t - 32) % 64 == 0), "source tap grid"
    )
    caps = {}
    for corner, master, pin, value in rows(folder / "loads.tsv", 4):
        k = (corner, master, pin)
        val = float(value)
        require(
            corner in ("tt", "ff") and k not in caps and math.isfinite(val) and val > 0,
            "invalid or duplicate capacitance",
        )
        caps[k] = val
    keys = []
    points = []
    hard = []
    loads = []
    masters = []
    for x, y, h, master, pin, inst in rows(folder / "sinks.tsv", 6):
        require(
            h in ("0", "1")
            and (h == "1" or (master.startswith("DFF") and pin == "CLK")),
            "unsupported sink",
        )
        keys.append((inst, pin))
        points.append((int(x), int(y)))
        hard.append(h == "1")
        masters.append(master)
        pair = [caps.get((corner, master, pin)) for corner in ("tt", "ff")]
        require(None not in pair, "missing TT or FF load")
        loads.append(pair)
    require(
        len(keys) == 213445 and sum(hard) == 154 and len(set(keys)) == len(keys),
        "incomplete or duplicate sinks",
    )
    p = np.array(points, dtype=np.int64)
    require(np.all((p >= 0) & (p < DIE)), "source point out of bounds")
    block_rows = list(rows(folder / "boxes.tsv", 6))
    require(
        len(block_rows) == 178 and len({r[5] for r in block_rows}) == 178,
        "incomplete or duplicate block footprints",
    )
    macros = {(r[4], r[5]) for r in block_rows}
    require(
        all(
            bool(h) == ((master, key[0]) in macros)
            for h, master, key in zip(hard, masters, keys)
        ),
        "hard flag conflicts with block footprint",
    )
    boxes = rectangles([r[:4] for r in block_rows])
    pins = {}
    others = []
    for name, _, layer, *r in rows(folder / "pins.tsv", 7):
        if name in names:
            require(layer == "M7" and name not in pins, "duplicate or wrong layer")
            pins[name] = r
        elif layer == "M7":
            others.append(r)
    require(len(pins) == len(t) and len(others) == 4757, "incomplete M7 pin snapshot")
    pin_rect = rectangles([pins[n] for n in names])
    require(
        np.array_equal(pin_rect[:, :2] + pin_rect[:, 2:], 2 * t)
        and np.all(pin_rect[:, 2:] - pin_rect[:, :2] == [32, 768]),
        "source clock shape mismatch",
    )
    pg = []
    supplies = set()
    for net, kind, *r in rows(folder / "pg.tsv", 6):
        supplies.add(net)
        pg.append(r)
    require(
        supplies == {"VDD", "VSS"} and len(pg) == 239084, "incomplete M7 PG snapshot"
    )
    require(
        meta["sha256"] == {f: digest(folder / f) for f in FILES},
        "snapshot changed while reading",
    )
    return (
        meta,
        names,
        t,
        p,
        np.array(hard),
        keys,
        masters,
        np.array(loads),
        boxes,
        pin_rect,
        rectangles(others),
        rectangles(pg),
    )


def clearance(t, q, pins, others, pg, blocks):
    require(np.all((q - 32) % 64 == 0), "off grid")
    moved = np.any(t != q, axis=1)
    require(np.all((q[moved] > 3000) & (q[moved] < np.array(DIE) - 3000)), "die edge")
    current = pins + np.tile(q - t, (1, 2))

    def gap(box, near):
        x, y, u, v = box
        X, Y, U, V = near.T
        return int(np.maximum(np.maximum(x - U, X - u), np.maximum(y - V, Y - v)).min())

    margins = []
    for j, box in enumerate(current):
        if moved[j]:
            x, y = q[j]
            require(gap((x, y, x, y), blocks) > 2000, "macro clearance")
            require(
                np.abs(q - q[j]).sum(1)[np.arange(len(t)) != j].min() >= 3500,
                "tap separation",
            )
        margins.append(
            [gap(box, np.delete(current, j, axis=0)), gap(box, others), gap(box, pg)]
        )
    require(np.min(margins) >= 72, "M7 tap/pin/PG clearance")
    return np.array(margins)


def check_assignment(t, p, old, hard, loads, root, q, a):
    n = len(t)
    require(
        q.shape == t.shape
        and a.shape == old.shape
        and q.dtype == np.int64
        and a.dtype == np.int64,
        "invalid assignment shape or type",
    )
    require(
        np.all((q >= 0) & (q < DIE)) and np.all((a >= 0) & (a < n)),
        "invalid assignment index or coordinate",
    )
    require(np.all(t[root] == q[root]), "root relocation")
    require(
        np.all(a[hard] == old[hard]) and np.all(t[old[hard]] == q[a[hard]]),
        "macro owner or site changed",
    )
    dist = np.abs(p - q[a]).sum(1)
    require(np.all(dist[~hard] <= 400000), "register reach")
    count = np.bincount(a, minlength=n)
    require(count.max() <= 800 and count.min() > 0, "capacity or unused tap")
    require(
        loads.shape == (len(p), 2) and np.isfinite(loads).all() and (loads > 0).all(),
        "invalid loads",
    )

    def aggregate(idx):
        return np.column_stack(
            [np.bincount(idx, weights=w, minlength=n) for w in loads.T]
        )

    source, trial = aggregate(old), aggregate(a)
    require(
        np.isfinite(source).all()
        and np.isfinite(trial).all()
        and np.all(trial.max(0) <= source.max(0)),
        "peak TT/FF pin capacitance regression",
    )
    return count, source, trial


def generate(folder, destination, solver):
    inputs = read_snapshot(folder)
    meta, names, t, p, hard, keys, masters, loads, boxes, pins, others, pg = inputs
    old = nearest(p, t)
    q, a = solver(
        p.copy(), t.copy(), old.copy(), hard.copy(), names.copy(), boxes.copy()
    )
    root = names.tolist().index("clk")
    count, initial, trial = check_assignment(t, p, old, hard, loads, root, q, a)
    gaps = clearance(t, q, pins, others, pg, boxes)
    new = nearest(p, q)
    require(not destination.exists(), "output already exists")
    staging = Path(tempfile.mkdtemp(dir=destination.parent))
    try:
        with (staging / "ports.tsv").open("w") as f:
            print(
                "name",
                "x0",
                "y0",
                "x1",
                "y1",
                "load",
                "tt_fF",
                "ff_fF",
                "gap_peer",
                "gap_pin",
                "gap_pg",
                sep="\t",
                file=f,
            )
            for i, name in enumerate(names):
                print(
                    name, *t[i], *q[i], count[i], *trial[i], *gaps[i], sep="\t", file=f
                )
        with (staging / "assignments.tsv").open("w") as f:
            print(
                "instance",
                "pin",
                "master",
                "x",
                "y",
                "hard",
                "original",
                "target",
                sep="\t",
                file=f,
            )
            for i, key in enumerate(keys):
                print(
                    *key,
                    masters[i],
                    *p[i],
                    int(hard[i]),
                    names[old[i]],
                    names[a[i]],
                    sep="\t",
                    file=f,
                )

        def stats(coord, idx, cap):
            d = np.abs(p - coord[idx]).sum(1)
            lo = np.full_like(coord, 10000000)
            hi = np.zeros_like(coord)
            np.minimum.at(lo, idx[~hard], p[~hard])
            np.maximum.at(hi, idx[~hard], p[~hard])
            spans = np.maximum(0, (hi - lo).sum(1))
            return dict(
                peak_load=int(np.bincount(idx).max()),
                peak_tt_ff_fF=cap.max(0).tolist(),
                mean_nm=float(d.mean()),
                max_register_nm=int(d[~hard].max()),
                above400um=int(sum(d > 400000)),
                estimated_w_plus_h_over300um=int(sum(spans > 300000)),
                max_w_plus_h_nm=int(spans.max()),
            )

        result = dict(
            scope="offline only",
            snapshot=meta,
            moved=int(np.any(t != q, axis=1).sum()),
            explicit_hard_owners=int(sum(hard & (a != new))),
            nearest_over_cap=int(sum(np.bincount(new) > 800)),
            min_gap_nm=gaps.min(0).tolist(),
            original=stats(t, old, initial),
            candidate=stats(q, a, trial),
            reports={r.name: digest(r) for r in staging.iterdir()},
        )
        (staging / "report.json").write_text(
            json.dumps(result, sort_keys=True, indent=2) + "\n"
        )
        staging.rename(destination)
    finally:
        if staging.exists():
            shutil.rmtree(staging)
    return result


if __name__ == "__main__":
    from tap_cluster_solver import propose

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--snapshot-sha256", required=True, help="Reviewed snapshot.json digest"
    )
    args = parser.parse_args()
    require(
        digest(args.snapshot / "snapshot.json") == args.snapshot_sha256,
        "unexpected manifest",
    )
    generate(args.snapshot, args.output, propose)
