"""Rebuild boundary windows and landing distances from the enlarged KV row."""
import copy
import math
from collections import Counter, defaultdict

import cland_band_fit as fit
import schema
from landing_band_core import hard_ring_buses


def port_windows(plan, types):
    """Project resolved abutting port windows into each replica's master frame."""
    windows = defaultdict(set)
    for pr in plan.ports.values():
        for end in ("src", "dst"):
            n = pr[end]["part"]
            if n not in plan.parts or plan.parts[n]["type"] not in types:
                continue
            face = pr["face"] if end == "src" or pr["src"]["part"] == schema.DIE_PART else schema.OPP[pr["face"]]
            type_face = plan.type_face(n, face)
            x0, y0, x1, y1 = plan.rect(n)
            pts = [(x0 if face == "W" else x1, v) if face in ("E", "W")
                   else (v, y0 if face == "S" else y1) for v in pr["window_um"]]
            axis = 1 if type_face in ("W", "E") else 0
            span = sorted(round(plan.to_type(n, xy)[axis], 6) for xy in pts)
            windows[plan.parts[n]["type"], pr[end]["bus"]].add((type_face, *span))
    return windows


def fit_band(rect, width, height, obstacles, pin):
    """Try the existing shape first, then preserve its area at alternative aspects."""
    area = fit.area(rect)
    shapes = [rect]
    for aspect in (1, 2, 0.5, 4, 0.25, 8, 0.125):
        h = math.ceil(math.sqrt(area / aspect) / fit.ROW) * fit.ROW
        w = math.ceil(area / h / fit.SITE) * fit.SITE
        shapes.append([rect[0], rect[1], rect[0] + w, rect[1] + h])
    for shape in shapes:
        found = fit.resite(shape, area, width, height, obstacles, pin)
        if found is not None:
            return found
    return None


def refresh(plan_raw, plan_path, side, grown):
    plan = schema.Plan(plan_raw, plan_path)
    windows = port_windows(plan, grown)
    counts, far_corners = Counter(), []
    for tn in sorted(grown):
        t = plan_raw["partition_types"][tn]
        w, h = t["outline_um"]
        info = side["collector"]["types"][tn]
        lc = t["clock"]["landing_contract"]
        hard = hard_ring_buses(t)
        src = {s["name"]: s for s in lc["collector_local_sources"]}
        side_src = {s["name"]: s for s in info["local_sources"]}
        for bus in sorted(set(info["bus_geometry"]) | set(lc["bands"])):
            choices = windows.get((tn, bus))
            if not choices:
                counts["no_current_port"] += 1
                continue
            if len(choices) != 1:
                raise ValueError(f"{tn}.{bus}: replicas have different boundary windows: {sorted(choices)}")
            face, lo, hi = next(iter(choices))
            geom = info["bus_geometry"].get(bus)
            if geom:
                if (geom["face"], *geom["window_um"]) != (face, lo, hi):
                    counts["replaced_windows"] += 1
                geom.update(face=face, window_um=[lo, hi])
            mid = round((lo+hi)/2, 6)
            pin = [0 if face == "W" else w, mid] if face in ("E", "W") else [mid, 0 if face == "S" else h]
            for source in (src.get(bus), side_src.get(bus)):
                if source and "pin_xy_um" in source:
                    source["pin_xy_um"] = list(pin)    # xy_um is the collector's internal status seat.
            band = lc["bands"].get(bus)
            if not band or not band.get("rect_um"):
                continue
            rect = band["rect_um"]
            hop = max(fit.hop(r,pin) for r in band.get("rects_um") or [rect])
            active = not band.get("hard_core") and bus not in hard
            if active and hop > 405.000001:
                far_corners.append(dict(type=tn,bus=bus,max_pin_to_band_hop_um=round(hop,3)))
            band["max_pin_to_band_hop_um"] = round(hop,3)
            # Signed hard children have no emitted ring group. The physically occupied
            # rectangle is in the hard_cores table; retain historical sizing records.
            for other in (src.get(bus,{}).get("band"),info["bands"].get(bus),side_src.get(bus,{}).get("band")):
                if not other or not other.get("rect_um"):
                    continue
                if active:
                    other["rect_um"] = list(band["rect_um"])
                    if band.get("rects_um"):
                        other["rects_um"] = copy.deepcopy(band["rects_um"])
                    elif "rects_um" in other:
                        del other["rects_um"]
                other["max_pin_to_band_hop_um"] = round(max(fit.hop(r,pin) for r in other.get("rects_um") or [other["rect_um"]]),3)
            counts["bands"] += 1
    return dict(counts=dict(counts),soft_band_corner_bounds_over_405=far_corners)
