"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): frame_shift_um declaration for an x-cut die stretch: per stretched type the cuts in ITS type frame [0, total add, [[x, add]]]
(frame_shift.py CUTS form) so row_normalize remaps taps / relays against the base seen in the stretched frame."""


def declare(base, new, die_xcuts):
    fs = new.setdefault("frame_shift_um", {})
    pt = base["partition_types"]
    got = {}
    for p in base["partitions"]:
        tn = p["type"]
        w, x0 = pt[tn]["outline_um"][0], p["origin_um"][0]
        flip = p.get("orient", "R0") in ("MY", "R180")
        cuts = []
        for u, add in die_xcuts:
            if x0 + 1e-6 < u < x0 + w - 1e-6:
                cuts.append([round(x0 + w - u if flip else u - x0, 6), add])
        if not cuts:
            continue
        cuts.sort()
        if got.setdefault(tn, cuts) != cuts and any(abs(a[0] - b[0]) > 1e-3 or a[1] != b[1] for a, b in zip(got[tn], cuts)):
            raise ValueError(f"frame_shift: {tn} instances cut differently: {got[tn]} vs {cuts}")
    for tn, cuts in got.items():
        old = fs.get(tn) or [0.0, 0.0]
        if len(old) > 2 and old[2]:
            raise ValueError(f"frame_shift: {tn} already declares cuts")
        fs[tn] = [old[0], round(old[1] + sum(g for _, g in cuts), 6), cuts]
    return got
