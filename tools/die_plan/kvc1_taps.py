"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): KV-AREA-C1: after the die x stretch, move every density-mode ADDED clock tap that the kit rule (taps.density_taps) would
refuse (new density base taps in the opened street) to the nearest legal site.  added_tap_recentre handles grid+explicit /
explicit only.  Same legality test as taps.density_taps; nothing is added or dropped."""
import schema as S
import taps


def legalize(new, tns, plan_path, step=1.08, reach=250.0):
    from placement_obstacles import placement_boxes
    P = S.Plan(new, plan_path)
    offs = []
    n = int(reach / step)
    for i in range(-n, n + 1):
        for j in range(-(n - abs(i)), n - abs(i) + 1):
            offs.append((abs(i) + abs(j), i * step, j * step))
    offs.sort()
    moved = {}
    for tn in sorted(tns):
        t = new["partition_types"].get(tn)
        ck = (t or {}).get("clock") or {}
        table = ck.get("added_taps") or []
        if ck.get("tap_mode") != "density" or not table:
            continue
        eps = 1e-8
        w, h = t["outline_um"]
        clear = S.type_tap_clear(t)
        boxes = list(placement_boxes(t, halo=clear).values())
        boxes += [(a - clear, b - clear, c + clear, d + clear) for a, b, c, d in ck.get("keepouts_um", [])]
        base = taps._density_base(P, tn, True)
        taken = [(x, y) for _, x, y, _ in S.core_taps(P, tn)] + [(x, y) for _, x, y, _, _ in base]

        def legal(x, y):
            return (clear - eps <= x <= w - clear + eps and clear - eps <= y <= h - clear + eps
                    and not any(abs(x - a) < clear - eps and abs(y - b) < clear - eps for a, b in taken)
                    and not any(a + eps < x < c - eps and b + eps < y < d - eps for a, b, c, d in boxes))
        later = [tuple(map(float, p["xy"])) for p in table]
        for k, p in enumerate(table):
            x0, y0 = later[k]
            if not legal(x0, y0):
                for d, dx, dy in offs:
                    x, y = round(x0 + dx, 3), round(y0 + dy, 3)
                    # prefer a site that does not push a later added tap off its own place
                    if legal(x, y) and not any(abs(x - a) < clear - eps and abs(y - b) < clear - eps for a, b in later[k + 1:]):
                        p["xy"] = [x, y]
                        moved.setdefault(tn, []).append(dict(index=k, name=p["name"], old_xy=[x0, y0], new_xy=[x, y], move_um=round(d * step, 3)))
                        break
                else:
                    raise ValueError(f"{tn}: added tap {p['name']} at {[x0, y0]} has no legal site within {reach} um")
            taken.append(tuple(map(float, p["xy"])))
    return moved
