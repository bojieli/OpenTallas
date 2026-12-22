#!/usr/bin/env python3
"""apply_face_pin_um.py PLAN_IN PLAN_OUT --csv PINS.csv --expect-csv-sha256 SHA --part PART --face E --why TEXT [--dry]

KV-PV-REBUILD 12-22 (COORD seam decision): the EAST face of the placeholder kv3_pv_v3 (die part pv_S_3) takes the pin positions of the real,
counted partner (DIE-KV r1222/v3_required_E_pins.csv: v3_pin, layer_c5, y_c5_um, layer_real_v3e_partner, y_required_um, dy_um, ...).
One generated step, receipted by the CSV's sha256.

For every die port with an end (PART, bus) whose bus is named in the CSV: port["pin_um"] = the CSV y of bit 0..n-1 (type frame y + the part's
origin y; PART must be R0 so the type frame is the die frame) and port["window_um"] = their envelope.  schema.pin_positions then judges the
coordinates exactly like the plan loader does (one per pin, on a track of the pin's layer layers[bit % n], inside the window, off the PG stripe
bands, one pin per layer track).  Both ends of a die port take the same coordinates, so the abutting placeholder partner follows.
Refuses (rc 1, writes nothing) unless: the CSV sha256 equals --expect-csv-sha256; every CSV bus names exactly one port end on PART's
--face; the CSV rows of a bus cover bits 0..n-1 once and n = the port's pin count (width + epoch pin); the CSV layer of each pin equals
layers[bit % n]; PART is R0; every pin lies inside the type outline; no two pins of PART's --face share a layer and a position (pins of ports
the CSV does not name are included in that check); pin_positions accepts the coordinates.
Writes PLAN_OUT (compact JSON like the input) and PLAN_OUT.face_pins.receipt.json (csv sha, plan in/out sha, per port old window, new window,
pin count, max |dy|)."""
import argparse
import collections
import csv
import hashlib
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import schema as S  # noqa: E402

OPP = {"E": "W", "W": "E", "N": "S", "S": "N"}


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


class FacePinError(Exception):
    pass


def read_csv(path):
    by = collections.defaultdict(dict)
    for r in csv.DictReader(open(path)):
        m = re.match(r"^(.*)\[(\d+)\]$", r["v3_pin"])
        if not m:
            raise FacePinError(f"csv pin {r['v3_pin']!r} is not bus[bit]")
        bus, bit = m.group(1), int(m.group(2))
        if bit in by[bus]:
            raise FacePinError(f"csv pin {r['v3_pin']} twice")
        by[bus][bit] = (float(r["y_required_um"]), r["layer_real_v3e_partner"])
    return by


def apply(raw, by, part, face):
    """-> (changes, new ports) editing raw in place; raises FacePinError"""
    p = next((x for x in raw["partitions"] if x["name"] == part), None)
    if p is None:
        raise FacePinError(f"no partition {part}")
    if p.get("orient", "R0") != "R0":
        raise FacePinError(f"{part} is {p.get('orient')}: the CSV frame is the R0 type frame")
    t = raw["partition_types"][p["type"]]
    W, H = t["outline_um"]
    oy = float(p["origin_um"][1])
    layers = S.Plan(json.loads(json.dumps(raw)), "<in-memory>").layers
    want = set(by)
    seen, changes = set(), []
    for port in raw["ports"]:
        for side in ("src", "dst"):
            e = port[side]
            if e.get("part") != part or e.get("bus") not in want:
                continue
            f = port["face"] if side == "src" else OPP[port["face"]]
            if f != face:
                raise FacePinError(f"port {port['id']} bus {e['bus']} leaves {part} on face {f}, not {face}")
            bus = e["bus"]
            if bus in seen:
                raise FacePinError(f"bus {bus} names more than one port end on {part}")
            seen.add(bus)
            n = S.port_pins_count(port)
            rows = by[bus]
            if sorted(rows) != list(range(n)):
                raise FacePinError(f"{bus}: csv has bits {len(rows)} (max {max(rows)}), the port has {n} pins")
            names = port["layers"]
            ys = []
            for b in range(n):
                y, ln = rows[b]
                if ln != names[b % len(names)]:
                    raise FacePinError(f"{bus}[{b}]: csv layer {ln} != port layer {names[b % len(names)]}")
                if not (0.0 < y < H):
                    raise FacePinError(f"{bus}[{b}]: y {y} outside the type outline 0..{H}")
                ys.append(round(y + oy, 6))
            old = list(port["window_um"])
            port["pin_um"] = ys
            port["window_um"] = [min(ys), max(ys)]
            S.pin_positions(dict(port), layers)            # raises ValueError on off-track / PG band / shared track / outside window
            changes.append(dict(port=port["id"], bus=bus, side=side, pins=n, old_window_um=old, new_window_um=port["window_um"]))
    missing = want - seen
    if missing:
        raise FacePinError(f"csv buses with no port end on {part}: {sorted(missing)[:5]}")
    # no two pins of the face on one layer + position (including ports the csv does not name)
    pos = {}
    for port in raw["ports"]:
        for side in ("src", "dst"):
            e = port[side]
            if e.get("part") != part:
                continue
            f = port["face"] if side == "src" else OPP[port["face"]]
            if f != face:
                continue
            for b, ln, c in S.pin_positions(dict(port, pg_free=False) if not port.get("pg_free") else port, layers):
                k = (ln, round(c, 3))
                if k in pos:
                    raise FacePinError(f"pins {port['id']}[{b}] and {pos[k]} share {ln} at {c}")
                pos[k] = f"{port['id']}[{b}]"
    return changes


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan_in")
    ap.add_argument("plan_out")
    ap.add_argument("--csv", required=True)
    ap.add_argument("--expect-csv-sha256", required=True)
    ap.add_argument("--part", required=True)
    ap.add_argument("--face", required=True, choices=list("NSEW"))
    ap.add_argument("--why", required=True)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    try:
        if sha(a.csv) != a.expect_csv_sha256:
            raise FacePinError(f"csv sha256 {sha(a.csv)} != --expect-csv-sha256")
        if Path(a.plan_out).exists():
            raise FacePinError(f"{a.plan_out} exists")
        raw = json.loads(Path(a.plan_in).read_text())
        by = read_csv(a.csv)
        changes = apply(raw, by, a.part, a.face)
    except (FacePinError, ValueError) as e:
        print(f"APPLY-FACE-PIN-UM REFUSED: {e}")
        return 1
    print(f"APPLY-FACE-PIN-UM OK ports {len(changes)} pins {sum(c['pins'] for c in changes)}")
    if a.dry:
        return 0
    out = json.dumps(raw, separators=(",", ":")) + "\n"
    Path(a.plan_out).write_text(out)
    rec = dict(tool="apply_face_pin_um.py", csv=a.csv, csv_sha256=a.expect_csv_sha256, plan_in=a.plan_in, plan_in_sha256=sha(a.plan_in),
               plan_out_sha256=sha(a.plan_out), part=a.part, face=a.face, why=a.why, time=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               changes=changes)
    Path(a.plan_out + ".face_pins.receipt.json").write_text(json.dumps(rec, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
