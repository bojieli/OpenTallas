"""Keep landing geometry coherent when a KV PV column moves inside its outline."""
from copy import deepcopy

from clock_landing_plan import _hop
from kv_frame_windows import fit_band
import cland_band_fit as fit
from landing_band_core import inter
from placement_obstacles import placement_boxes


def sync(t, moves, side=None):
    contract = t["clock"]["landing_contract"]
    bands = contract["bands"]
    cores = {h["inst"]: h for h in t["hard_cores"]}
    boxes = placement_boxes(t)
    sources = {s["name"]: s for s in contract["collector_local_sources"]}
    side_sources = {s["name"]: s for s in side["local_sources"]} if side else {}
    touched = {}
    for bus, band in bands.items():
        owner = band.get("hard_core")
        old = list(band["rect_um"]) if band.get("rect_um") else None
        if owner in moves:
            x, y = cores[owner]["origin_um"]
            w, h = cores[owner]["outline_um"]
            rect = [x, y, round(x+w, 6), round(y+h, 6)]
        elif old and not owner:
            hits = [boxes[n] for n in moves if inter(old, boxes[n])]
            if not hits:
                continue
            if band.get("rects_um"):
                raise ValueError(f"{bus}: moving a multi-rectangle soft landing requires a new fit")
            obstacles = fit.obstacles(t, "PV", None, None, contract, bus)
            rect = fit_band(old, *t["outline_um"], obstacles, sources[bus]["pin_xy_um"])
            if rect is None:
                raise ValueError(f"{bus}: no legal landing band beside moved column within reach")
        else:
            continue
        if band.get("rects_um"):
            raise ValueError(f"{bus}: a hardened landing has multiple band rectangles")
        pin = sources[bus]["pin_xy_um"]
        band["rect_um"] = rect
        band["max_pin_to_band_hop_um"] = round(_hop(rect,*pin),3)
        copies = [sources[bus]["band"]]
        if side is not None:
            copies.extend((side["bands"][bus],side_sources[bus]["band"]))
        for replica in copies:
            for key in ("rect_um", "max_pin_to_band_hop_um"):
                replica[key] = deepcopy(band[key])
        touched[bus] = dict(old=old,new=rect,max_pin_to_band_hop_um=band["max_pin_to_band_hop_um"])
    return touched
