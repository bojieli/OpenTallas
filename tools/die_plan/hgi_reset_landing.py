#!/usr/bin/env python3
"""Prepare a separate HGI plan for paired child and parent regeneration.

The ASAP7 VIA67 default has 54x32 nm M6, 32x32 nm V6 and 32x54 nm M7.
A legal M6 wire centre alone can leave part of its M7 enclosure off the pin.
Keep every crossing track inside the pin safe, even if the router picks the
one nearest a PG stripe. This is a plan screen, not a routed DRC result.
"""
import argparse
import hashlib
import json
import os
import tempfile
from pathlib import Path

import landing_contract as LC
import landing_route
import pg_access as PG
import schema
from start_provider_plan import pin_rect

TYPES = ("kv3_hgi_v1__cl141fc26e", "kv3_hgi_v1__cl42bc8b12",
         "kv3_hgi_v6", "kv3_hgi_v7", "kv3_hgi_v8")
PORT = "cland_raw_reset_out"
# VIA67 half extents in um, including the cut.
VIA = {"M6": (.027, .016), "V6": (.016, .016), "M7": (.016, .027)}
DX, DY = .040, .216
EPS = 1e-8


def access(x, y):
    """All M6 tracks crossing this M7 pin, or [] for an unsafe site."""
    if not PG.tracks_in("M7", x, x):
        return []
    # PG.track_clear already reserves a wire half width.
    for layer, coord, half in (("M7", x, DX), ("M6", y, DY)):
        margin = PG.WIDE_SPACING_UM + half - PG.WIRE_W[layer] / 2
        if not PG.track_clear(layer, coord, margin, LC.PLAN_PG_PHASES):
            return []
    tracks = PG.tracks_in("M6", y - DY, y + DY)
    for track in tracks:
        if any(hx > DX or abs(track-y) + hy > DY + EPS for hx, hy in VIA.values()):
            return []
        if not PG.track_clear("M6", track):
            return []
    return tracks


def target(plan, name):
    typ = plan.types[name]
    if typ.get("hard") or not LC.pg_rule_applies(plan, typ):
        raise ValueError(f"{name}: fixed or exempt type")
    pins = typ["clock"]["landing_contract"]
    if pins.get("physical_qualified"):
        raise ValueError(f"{name}: already qualified")
    pin, = [p for p in pins["pins"] if p["name"] == PORT]
    if (pin["layer"], pin["dir"], pin["kind"]) != ("M7", "out", "ctl"):
        raise ValueError(f"{name}: unexpected raw reset interface")
    return pin


def clear(plan, name, x, y):
    typ = plan.types[name]
    if not LC._pg_interior(typ, (x, y)):
        return False
    for p in typ["clock"]["landing_contract"]["pins"]:
        if p["name"] == PORT or p["layer"] not in ("M6", "M7"):
            continue
        height = LC._pin_h(typ, p["name"], LC.pin_tall(plan, typ))
        for xy in (p["xy_um"], LC.on_track(plan, p["layer"], *p["xy_um"])):
            if (abs(xy[0]-x) < 2*DX + PG.WIDE_SPACING_UM - EPS and
                    abs(xy[1]-y) < height/2 + DY + PG.WIDE_SPACING_UM - EPS):
                return False
    for core in typ.get("hard_cores", []):
        a, b = core["origin_um"]
        w, h = core["outline_um"]
        mx, my = DX + PG.WIDE_SPACING_UM, DY + PG.WIDE_SPACING_UM
        if a-mx < x < a+w+mx and b-my < y < b+h+my:
            return False
    return True


def interfaces(plan, name, x, y):
    expected = (f"place_pin -pin_name {{{PORT}}} -layer M7 -location "
                f"{{{x:.4f} {y:.4f}}} -pin_size {{{LC.pin_size('M7')}}}")
    parent, = [p for p in landing_route.scalar_pins(plan, name) if p["name"] == PORT]
    if (LC.io_tcl(plan, name).count(expected) != 1 or parent["xy_um"] != [x, y]
            or parent["layer"] != "M7"):
        raise ValueError(f"{name}: die abstract / child mismatch")
    sites = {}
    for part, rec in plan.parts.items():
        if rec["type"] != name:
            continue
        pt = plan.to_die(part, (x, y))
        if pin_rect(plan, part, PORT) != list(pt)*2:
            raise ValueError(f"{part}: parent pin mismatch")
        sites[part] = [round(q, 6) for q in pt]
    if not sites:
        raise ValueError(f"{name}: missing parent instance")
    return sites


def prepare(raw, path=None):
    """Copy only changed paths. Leave the input and all other types untouched."""
    plan = schema.Plan(raw, path)
    for layer in ("M6", "M7"):
        rec = plan.layers[layer]
        if ((rec["pitch_um"], rec["offset_um"]) != PG.TRACKS[layer]
                or rec["dir"] != ("H" if layer == "M6" else "V")):
            raise ValueError(f"{layer}: unsupported grid")
    old, = {tuple(target(plan, name)["xy_um"]) for name in TYPES}
    x, original = old
    for name in TYPES:
        interfaces(plan, name, *old)
    # Place symmetrically between M6 tracks. Search up to one PG period.
    candidates = sorted((i*.064 for i in range(round(original/.064)-68,
                                                round(original/.064)+69)),
                        key=lambda q: (abs(q-original), -q))
    for y in [original] + [round(q, 6) for q in candidates]:
        if (abs(y-original) <= 4.32 + EPS and access(x, y)
                and all(clear(plan, name, x, y) for name in TYPES)):
            break
    else:
        raise ValueError("no common VIA67-safe site within one M6 PG period")

    types = dict(raw["partition_types"])
    for name in TYPES:
        typ = types[name]
        clock = typ["clock"]
        contract = clock["landing_contract"]
        pin, = [p for p in contract["pins"] if p["name"] == PORT]
        if pin != target(plan, name):
            raise ValueError(f"{name}: plan resolver changed raw site")
        pins = [dict(p, xy_um=[x, y]) if p is pin else p for p in contract["pins"]]
        types[name] = dict(typ, clock=dict(clock, landing_contract=dict(contract, pins=pins)))
    out = dict(raw, partition_types=types)
    revised = schema.Plan(out, path)
    sites = {}
    for name in TYPES:
        sites[name] = interfaces(revised, name, x, y)
        if not clear(revised, name, x, y):
            raise ValueError(f"{name}: resolved site blocked")
        prefix = f"place_pin -pin_name {{{PORT}}} -layer M7 -location "
        expected = LC.io_tcl(plan, name).replace(prefix + f"{{{x:.4f} {original:.4f}}}",
                                                 prefix + f"{{{x:.4f} {y:.4f}}}")
        if expected != LC.io_tcl(revised, name):
            raise ValueError(f"{name}: collateral landing move")
    return out, dict(port=PORT, before_um=old, after_um=[x, y],
                     m6_um=access(x, y), parent_um=sites)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("output", type=Path, help="new plan in the original directory")
    args = parser.parse_args()
    if args.output.parent.resolve() != args.plan.parent.resolve():
        parser.error("keep relative plan dependencies in the same directory")
    data = args.plan.read_bytes()
    out, report = prepare(json.loads(data), args.plan)
    report["source_sha256"] = hashlib.sha256(data).hexdigest()
    with tempfile.NamedTemporaryFile(mode="w", dir=args.output.parent) as f:
        json.dump(out, f, indent=2, sort_keys=True, allow_nan=False)
        f.write("\n")
        f.flush()
        os.link(f.name, args.output)  # atomic publish, fail if the output exists
    report["output_sha256"] = hashlib.sha256(args.output.read_bytes()).hexdigest()
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
