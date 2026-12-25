"""Offline T3 placement with explicit parent halo and reset-site checks."""

import argparse
import copy
import json
from pathlib import Path
import shutil
import tempfile
from types import SimpleNamespace

import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist

import placement_obstacles
import reset_tree
import schema
import tap_cluster_plan as study
import tap_cluster_solver
import taps
from tap_cluster_plan import require

TYPE = "svc_lo_dsdv_svc_rs__t3"


def snapped_cores(child, snapshot):
    nominal = {
        name: (nm(x), nm(y))
        for name, x, y, _ in schema.core_taps(
            SimpleNamespace(types={TYPE: child}), TYPE
        )
    }
    require(set(nominal) == {f"clk_c{i}" for i in range(32)}, "early clock labels")
    placed = {}
    for name, _, layer, x, y, u, v in study.rows(snapshot / "pins.tsv", 7):
        if name not in nominal:
            continue
        require(layer == "M7" and name not in placed, "invalid early pin")
        center = (int(x) + int(u), int(y) + int(v))
        require(
            all(
                (z - 64) % 128 == 0 and abs(z - 2 * c) <= 64
                for z, c in zip(center, nominal[name])
            ),
            "early clock center mismatch",
        )
        placed[name] = tuple(z // 2 for z in center)
    require(placed.keys() == nominal.keys(), "missing early pin")
    return np.array(list(placed.values()))


def nm(v):
    scaled = float(v) * 1000
    require(abs(scaled - round(scaled)) < 1e-6, "non-integral nm")
    return round(scaled)


def check_view(child, names, original, proposed, clear):
    """Test an isolated type copy. Return the required reset freeze, never a plan."""
    require(clear in (8640, 4320), "unsupported tap clearance")
    typ = copy.deepcopy(child)
    ck = typ["clock"]
    require(tuple(map(nm, typ["outline_um"])) == study.DIE, "outline mismatch")
    require(
        ck.get("tap_mode") == "explicit" and ck.get("child_root_taps") is None,
        "requires explicit taps",
    )
    require(nm(schema.type_tap_clear(typ)) == 8640, "unexpected source clearance")
    require(not typ.get("reset", {}).get("local_taps_um"), "extra reset sites")
    require(not typ.get("reset", {}).get("consumer_sites_um"), "existing reset freeze")
    ref = SimpleNamespace(types={TYPE: typ})
    source = taps.explicit_tap_sites(ref, TYPE)
    by = {k: (nm(x), nm(y)) for k, x, y in source}
    require(
        len(source) == len(names) == len(by)
        and by == dict(zip(names, map(tuple, original))),
        "source tap mismatch",
    )
    require(len(schema.core_taps(ref, TYPE)) == 32, "core tap count")
    require(len(proposed) == len(names), "proposed tap count")
    loc = {k: [int(x) / 1000, int(y) / 1000] for k, (x, y) in zip(names, proposed)}
    for row in ck["taps"]:
        if row.get("kind") != "core":
            row["xy"] = loc[row["name"]]
    ck["tap_clear_um"] = clear / 1000
    typ.setdefault("reset", {})["consumer_sites_um"] = [list(r) for r in source]
    trial = SimpleNamespace(types={TYPE: typ})
    checked = taps.explicit_tap_sites(trial, TYPE)
    require(
        {k: (nm(x), nm(y)) for k, x, y in checked}
        == dict(zip(names, map(tuple, proposed))),
        "proposed tap mismatch",
    )
    require(reset_tree._taps(trial, TYPE) == source, "reset index or site changed")
    return source


def lattice(child, occupied, boxes, clear, offset):
    """One offset per trial ensures 8.64 um minimum candidate-to-candidate pitch."""
    pts = np.array(
        [
            (x + offset, y + offset)
            for x in range(9120, study.DIE[0], 8640)
            for y in range(8672, study.DIE[1], 8640)
        ],
        dtype=np.int64,
    )
    pts = pts[((pts >= clear) & (pts <= np.array(study.DIE) - clear)).all(1)]
    ref = SimpleNamespace(types={TYPE: child})
    core = [(nm(x), nm(y)) for _, x, y, _ in schema.core_taps(ref, TYPE)]
    avoid = np.vstack([occupied, core])
    pts = pts[cKDTree(avoid).query(pts, p=np.inf)[0] >= clear]
    rect = list(placement_obstacles.placement_boxes(child).values())
    rect.extend(child["clock"].get("keepouts_um", []))
    for x, y, u, v in [tuple(map(nm, r)) for r in rect] + list(boxes):
        pts = pts[
            (pts[:, 0] <= x - clear)
            | (pts[:, 1] <= y - clear)
            | (pts[:, 0] >= u + clear)
            | (pts[:, 1] >= v + clear)
        ]
    return pts


def match(p, group, proposed, moving, points):
    """Assign each moving cluster to one site within 400 um of all its registers."""
    if len(points) < len(moving):
        return None
    uv = points @ np.array([[1, 1], [1, -1]])
    cost = cdist(proposed[moving], points, "cityblock")
    for row, j in enumerate(moving):
        xy = p[group == j] @ np.array([[1, 1], [1, -1]])
        far = np.maximum(xy.max(0) - uv, uv - xy.min(0)).max(1)
        cost[row, far > 400000] = np.inf
    try:
        _, chosen = linear_sum_assignment(cost)
    except ValueError:
        return None
    result = proposed.copy()
    result[moving] = points[chosen]
    return result


def solve(child, clear, p, t, owner, hard, names, boxes, early):
    check_view(child, names, t, t, clear)
    proposed, group = tap_cluster_solver.propose(p, t, owner, hard, names, boxes)
    moving = np.flatnonzero((proposed != t).any(1))
    require(len(moving) > 0 and "clk" not in names[moving], "invalid movement set")
    require(not set(moving) & set(group[hard]), "moving a macro owner")
    fixed = np.vstack([t[(proposed == t).all(1)], early])
    choices = []
    for offset in (0, 4352):
        points = lattice(child, fixed, boxes, clear, offset)
        site = match(p, group, proposed, moving, points)
        if site is not None:
            distance = np.abs(p - site[group]).sum(1)
            choices.append(((distance[~hard].max(), distance.sum()), site))
    require(choices, "no feasible parent lattice for this clustering and clearance")
    final = min(choices, key=lambda r: r[0])[1]
    check_view(child, names, t, final, clear)
    return final, group


def run(snapshot, child_file, output, snapshot_sha, child_sha, clear):
    require(not output.exists(), "output already exists")
    require(
        study.digest(snapshot / "snapshot.json") == snapshot_sha, "unexpected snapshot"
    )
    require(study.digest(child_file) == child_sha, "unexpected parent type")
    child = json.loads(child_file.read_text())
    proof = {}

    def solver(p, t, owner, hard, names, boxes):
        final, a = solve(
            child,
            clear,
            p,
            t,
            owner,
            hard,
            names,
            boxes,
            snapped_cores(child, snapshot),
        )
        proof["required_reset_consumer_sites_um"] = check_view(
            child, names, t, final, clear
        )
        return final, a

    tmp = Path(tempfile.mkdtemp(dir=output.parent))
    try:
        folder = tmp / "candidate"
        result = study.generate(snapshot, folder, solver)
        require(
            study.digest(snapshot / "snapshot.json") == snapshot_sha
            and study.digest(child_file) == child_sha,
            "inputs changed",
        )
        proof.update(
            scope="offline parent geometry only",
            type=TYPE,
            parent_type_sha256=child_sha,
            clearance_nm=clear,
            snapshot_sha256=snapshot_sha,
            report_sha256=study.digest(folder / "report.json"),
        )
        (folder / "parent_geometry.json").write_text(json.dumps(proof, indent=2) + "\n")
        require(not output.exists(), "output already exists")
        folder.rename(output)
        return result
    finally:
        shutil.rmtree(tmp)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("snapshot", type=Path)
    cli.add_argument("child", type=Path)
    cli.add_argument("output", type=Path)
    cli.add_argument("--snapshot-sha256", required=True)
    cli.add_argument("--type-sha256", required=True)
    cli.add_argument("--clearance-nm", type=int, choices=(8640, 4320), default=8640)
    opts = cli.parse_args()
    run(
        opts.snapshot,
        opts.child,
        opts.output,
        opts.snapshot_sha256,
        opts.type_sha256,
        opts.clearance_nm,
    )
