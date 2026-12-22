#!/usr/bin/env python3
"""apply_face_pin_um.py PLAN_IN PLAN_OUT --csv PINS.csv --expect-csv-sha256 SHA --part PART --face E --why TEXT [--dry]

KV-PV-REBUILD 12-22 (COORD seam decision): the EAST face of the placeholder kv3_pv_v3 (die part pv_S_3) takes the pin positions of the real,
counted partner (DIE-KV r1222/v3_required_E_pins.csv: v3_pin, layer_c5, y_c5_um, layer_real_v3e_partner, y_required_um, dy_um, ...).
One generated step, receipted by the CSV's sha256.  It uses the plan's own PIN-NORM form (schema.py: type bus face / window_um / layers /
order / pin_um, "pin_um = explicit TYPE-frame coordinate along face of every pin, bit 0 first, epoch pin last"): for every die port with an end
(PART, bus) named in the CSV the bus gets face, window_um (the envelope of the CSV y), layers, order and pin_um (the CSV y), and the port loses its
own face / layers / window_um / order so that Plan._resolve_port takes the geometry from the type (both ends of the port then carry the same
die coordinates, so the abutting partner follows).  PART's type must have exactly one instance and PART must be R0 (CSV frame = die frame).

Refuses (rc 1, writes nothing) unless: the CSV sha256 equals --expect-csv-sha256; every CSV bus names exactly one port end on PART's --face;
the port has no `segments`, and neither end's type bus already declares geometry; the rows of a bus cover bits 0..n-1 once, n = the port's pin
count (width + epoch pin); the CSV layer of each pin equals layers[bit % n]; every pin lies inside the type outline; and then, on the edited
plan built by schema.Plan, Plan.port_pins of each named port returns exactly the CSV coordinates (+ origin y) -- which also runs schema's own
track / PG-band / window / one-pin-per-track checks -- and no two pins of any port on PART's face (named or not) share a layer and a position.
Writes PLAN_OUT (compact JSON) and PLAN_OUT.face_pins.receipt.json (csv sha, plan in/out sha, per port old window, new window, pin count)."""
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


def apply(raw, by, part, face, plan_cls=None):
    """edit raw in place -> list of changes; raises FacePinError / ValueError"""
    plan_cls = plan_cls or S.Plan
    p = next((x for x in raw["partitions"] if x["name"] == part), None)
    if p is None:
        raise FacePinError(f"no partition {part}")
    if p.get("orient", "R0") != "R0":
        raise FacePinError(f"{part} is {p.get('orient')}: the CSV frame is the R0 type frame")
    ttype = p["type"]
    if sum(1 for x in raw["partitions"] if x["type"] == ttype) != 1:
        raise FacePinError(f"type {ttype} has more than one instance: its pins are shared, not a per-part edit")
    t = raw["partition_types"][ttype]
    W, H = t["outline_um"]
    oy = float(p["origin_um"][1])
    want, seen, changes = set(by), set(), []
    plan_types = raw["partition_types"]
    part_type = {x["name"]: x["type"] for x in raw["partitions"]}
    for port in raw["ports"]:
        for side in ("src", "dst"):
            e = port[side]
            if e.get("part") != part or e.get("bus") not in want:
                continue
            bus = e["bus"]
            f = port["face"] if side == "src" else OPP[port["face"]]
            if f != face:
                raise FacePinError(f"port {port['id']} bus {bus} leaves {part} on face {f}, not {face}")
            if bus in seen:
                raise FacePinError(f"bus {bus} names more than one port end on {part}")
            seen.add(bus)
            if port.get("segments"):
                raise FacePinError(f"port {port['id']} has die-frame segments")
            for sd in ("src", "dst"):
                pe = port[sd]
                if pe.get("part") in part_type:
                    for b in plan_types[part_type[pe["part"]]].get("buses", []):
                        if b["name"] == pe["bus"] and any(k in b for k in ("window_um", "face", "layers", "pin_um")):
                            raise FacePinError(f"port {port['id']}: bus {pe['bus']} of {pe['part']} already declares type geometry")
            n = S.port_pins_count(port)
            rows = by[bus]
            if sorted(rows) != list(range(n)):
                raise FacePinError(f"{bus}: csv has bits {len(rows)} (max {max(rows)}), the port has {n} pins")
            names = list(port["layers"])
            ys = []
            for b in range(n):
                y, ln = rows[b]
                if ln != names[b % len(names)]:
                    raise FacePinError(f"{bus}[{b}]: csv layer {ln} != port layer {names[b % len(names)]}")
                if not (0.0 < y < H):
                    raise FacePinError(f"{bus}[{b}]: y {y} outside the type outline 0..{H}")
                ys.append(y)
            tb = next((b for b in t["buses"] if b["name"] == bus), None)
            if tb is None:
                raise FacePinError(f"type {ttype} has no bus {bus}")
            old = list(port["window_um"])
            tb.update(face=face, window_um=[min(ys), max(ys)], layers=names, order=port.get("order", "lsb_low"), pin_um=ys)
            for k in ("face", "layers", "window_um", "order"):
                port.pop(k, None)
            changes.append(dict(port=port["id"], bus=bus, side=side, pins=n, old_window_um=old, new_window_um=tb["window_um"]))
    missing = want - seen
    if missing:
        raise FacePinError(f"csv buses with no port end on {part}: {sorted(missing)[:5]}")
    P = plan_cls(json.loads(json.dumps(raw)), "<in-memory>")
    by_port = {c["port"]: c for c in changes}
    pos = {}
    for pid, port in P.ports.items():
        for side in ("src", "dst"):
            e = port[side]
            if e.get("part") != part:
                continue
            if (port["face"] if side == "src" else OPP[port["face"]]) != face:
                continue
            pins = P.port_pins(pid)
            if pid in by_port:
                rows = by[e["bus"]]
                for b, ln, c in pins:
                    if abs(c - (rows[b][0] + oy)) > 5e-4:
                        raise FacePinError(f"{e['bus']}[{b}]: plan derives {c}, csv says {rows[b][0] + oy}")
            for b, ln, c in pins:
                k = (ln, round(c, 3))
                if k in pos:
                    raise FacePinError(f"pins {pid}[{b}] and {pos[k]} share {ln} at {c}")
                pos[k] = f"{pid}[{b}]"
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
