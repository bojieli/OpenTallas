"""Plan a pre-CTS placement trial for long runs of point-to-point buffers.

Source loop_strip.tcl, return_branch.tcl and repeater_rows.tcl in a disposable
OpenROAD run and use repeater_rows::export source.tsv. Run this script offline
with source.tsv and moves.tsv (NumPy). Review the proposed placement
and timing paths. Replay repeater_rows::apply moves.tsv on the same source.
Require check_placement, identical write_verilog output and fresh max/min STA.
For kv3_pv_v4n only, append v4n_data to both Tcl commands to consider mixed
wire and place buffer runs anchored at matching data latch and DFF pins.
No flow defaults change.

The search keeps both endpoints, all existing footprints and the orientation
of every cell. Each layer of the dynamic program contains the original site
and empty sites near an equal-spacing target. The edge cost penalizes long
Manhattan hops quadratically. This is a placement proxy, not extracted delay.
"""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import argparse

import numpy as np

from dpl_row_seed import cut


class _AnchoredRun(list):
    """The first and last records are a fixed launch latch and capture DFF."""


def load(source):
    rows = defaultdict(list)
    orient = {}
    runs, run = [], []
    grid = None
    cells = set()
    obstacles = False
    ended = False
    for line in source:
        words = line.rstrip("\n").split("\t")
        tag = words[0]
        if len(words) != {"G": 4, "W": 6, "B": 5, "R": 6, "E": 1, "V4N": 1, "END": 1}.get(tag):
            raise ValueError("invalid record width")
        if ended:
            raise ValueError("trailing data")
        if tag == "G" and grid is None:
            grid = tuple(map(int, words[1:]))
            pitch, height, dbu = grid
            if min(grid) <= 0:
                raise ValueError("invalid grid")
        elif tag == "END" and not run and rows:
            ended = True
        elif tag == "V4N" and len(run) >= 6:
            runs.append(_AnchoredRun(run))
            run = []
        elif tag == "E" and len(run) >= 7:
            runs.append(run)
            run = []
        elif tag in ("R", "W", "B") and grid:
            x, y, right, top = map(int, words[1:5])
            if right <= x or top <= y:
                raise ValueError("empty footprint")
            if tag == "B":
                if not rows:
                    raise ValueError("missing rows")
                obstacles = True
                # Rows precede obstacles. Block every row intersecting the box.
                first = y - (y - origin_y) % height
                for level in range(first, top, height):
                    if level in rows:
                        cut(rows[level], x, right)
                continue
            if not rows:
                if tag != "R":
                    raise ValueError("missing rows")
                origin_x, origin_y = x, y
            if (x - origin_x) % pitch or (right - x) % pitch or (y - origin_y) % height or top - y != height:
                raise ValueError("incompatible site geometry")
            if tag == "R":
                if obstacles or words[5] not in {"R0", "MX"}:
                    raise ValueError("incompatible row")
                if orient.setdefault(y, words[5]) != words[5]:
                    raise ValueError("mixed orientation at one level")
                if any(left < right and x < end for left, end in rows[y]):
                    raise ValueError("overlapping rows")
                rows[y].append((x, right))
                rows[y].sort()
            else:
                if not obstacles or not words[5] or words[5] in cells:
                    raise ValueError("missing footprints or invalid cell")
                cells.add(words[5])
                if y not in orient:
                    raise ValueError("unknown source row")
                run.append((words[5], x, y, right - x))
        else:
            raise ValueError(f"invalid record {tag}")
    if not ended:
        raise ValueError("incomplete snapshot")
    return rows, orient, runs, pitch, origin_x, dbu


def sites(rows, orient, pitch, origin, width, dbu):
    """Sample empty intervals. Leave a spare site at both ends of each buffer."""
    bins = defaultdict(dict)
    step = max(1, round(6 * dbu / pitch)) * pitch
    for y in sorted(rows):
        for left, right in rows[y]:
            start = left + pitch + (origin - left) % pitch
            for x in range(start, right - width - pitch + 1, step):
                bins[orient[y]].setdefault((x // step, y // step), (x, y))
    return {key: np.array(list(value.values())) for key, value in bins.items()}


def distance(a, b):
    return np.abs(a - b).sum(axis=-1)


def hops(points):
    return distance(points[1:], points[:-1])


def route(target, levels):
    """Select one position per layer, with all coordinates in microns."""
    cost = np.zeros(1)
    parents = []
    for j in range(1, len(levels)):
        a, b = levels[j - 1], levels[j]
        d = distance(a[:, None, :], b)
        edge = d**2 + 50*d + 6*np.maximum(0, d-230)**2
        total = cost[:, None] + edge
        parents.append(total.argmin(axis=0))
        cost = total.min(axis=0) + 1.5*distance(b, target[j]) + .5*distance(b, b[0])
    index = 0
    result = [index]
    for parent in reversed(parents):
        index = parent[index]
        result.append(index)
    return result[::-1]


def solve(rows, orient, runs, pitch, origin, dbu):
    if not runs:
        return []
    width = max(cell[3] for run in runs for cell in run)
    samples = sites(rows, orient, pitch, origin, width, dbu)
    occupied = defaultdict(set)
    candidates = []
    for run in runs:
        pos = np.array([[x+w/2, y] for _, x, y, w in run]) / dbu
        old = hops(pos)
        excess = old.sum() - distance(pos[0], pos[-1])
        # A misplaced central buffer can send the whole run backwards
        # even though none of the individual wires is particularly long.
        if isinstance(run, _AnchoredRun):
            consider = excess >= 300
        else:
            consider = old.max() > 280 and excess > 250
        if consider:
            candidates.append((excess, run, pos, old))
    moves = []
    pending = sorted(candidates, key=lambda c: (-c[0], c[1][0][0]))
    first_pass = len(pending)
    # Defer conflicted runs until all originally feasible plans are
    # reserved. Rebuild their candidate sets against the new occupancy.
    for index, item in enumerate(pending):
        if index == first_pass:
            # The first pass used one site per spatial bin. Try the
            # remaining sites in those bins, keeping all prior reservations.
            spare = {y: spans.copy() for y, spans in rows.items()}
            for row, used in occupied.items():
                for x in used:
                    cut(spare[row], x, x + pitch)
            samples = sites(spare, orient, pitch, origin, width, dbu)
        _, run, pos, old = item
        target = np.linspace(pos[0], pos[-1], len(run))
        levels = []
        for j, (_, x, y, w) in enumerate(run):
            points = [pos[j]]
            bank = samples.get(orient[y])
            if bank is not None and 0 < j < len(run)-1:
                want = target[j] * dbu - [w/2, 0]
                dist = np.abs(bank[:, 0]-want[0]) + np.abs(bank[:, 1]-want[1])
                kth = min(239, len(dist)-1)
                limit = np.partition(dist, kth)[kth]
                near = np.flatnonzero(dist <= limit)
                for u, v in bank[near[np.argsort(dist[near], kind="stable")[:240]]]:
                    if occupied[v].isdisjoint(range(u-pitch, u+w+pitch, pitch)):
                        points.append(((u+w/2)/dbu, v/dbu))
                    if len(points) >= 76:
                        break
            levels.append(np.array(points))
        # Consecutive layers can choose the same empty interval. Retry
        # without the later conflicting site, keeping the original fallback.
        for _ in range(1 if index < first_pass else 5):
            picks = route(target, levels)
            placed = np.array([level[k] for level, k in zip(levels, picks)])
            new = hops(placed)
            if new.sum() >= old.sum() or new.max() >= old.max() or new@new >= .8*(old@old):
                break
            trial = defaultdict(set)
            edits = []
            for j, ((name, x, y, w), k, (a, b)) in enumerate(zip(run, picks, placed)):
                if not k:
                    continue
                u, v = round(a*dbu - w/2), round(b*dbu)
                footprint = range(u-pitch, u+w+pitch, pitch)
                if not trial[v].isdisjoint(footprint):
                    if index < first_pass:
                        pending.append(item)
                    else:
                        levels[j] = np.delete(levels[j], k, axis=0)
                    break
                trial[v].update(footprint)
                edits.append((name, x, y, u, v))
            else:
                for row, used in trial.items():
                    occupied[row].update(used)
                moves.extend(edits)
                print(f"{run[0][0]} to {run[-1][0]}: {len(edits)} moves, "
                      f"length {old.sum():.2f} -> {new.sum():.2f}, max hop {old.max():.2f} -> {new.max():.2f} um")
                break
    return moves


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("moves", type=Path)
    args = parser.parse_args()
    data = args.source.read_bytes()
    moves = solve(*load(data.decode().splitlines()))
    if not moves:
        raise SystemExit("no qualifying moves")
    with args.moves.open("x") as out:
        print("SOURCE", sha256(data).hexdigest(), sep="\t", file=out)
        for move in moves:
            print(*move, sep="\t", file=out)


if __name__ == "__main__":
    main()
