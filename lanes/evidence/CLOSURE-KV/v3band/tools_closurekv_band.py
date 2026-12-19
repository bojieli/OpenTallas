#!/usr/bin/env python3
"""tools_closurekv_band.py PLAN_IN PLAN_OUT --type T --bus BUS --old-rects JSON --new-rects JSON --pin-window X0,Y0,X1,Y1
                           [--own-keepout X0,Y0,X1,Y1] --tools DIR --sidecar FILE --why W [--dry]
CLOSURE-KV 2026-12-19 (COORD decision 2): replace-only plan op on ONE landing band row of ONE type.
partition_types[T].clock.landing_contract.bands[BUS].rects_um (must equal --old-rects: the test) is replaced by --new-rects
(rect_um = the first new rect, as the existing multi-rect rows are written).  Nothing else in the plan changes.
Refuses (writes nothing): OUT exists; the row's rects_um differs from --old-rects; a new rect outside the outline less 17.28 um, off the
0.054 x 0.27 site/row grid (origin 4.32), overlapping another new rect, or overlapping the band tool's own planning obstacles
(cland_band_fit.obstacles: macros + clearance, clock keepouts + 8.64, other bands, ft sites, reset relay / start / status groups);
the summed area below the row's area_reserve_um2; any corner farther than 402.84 um (Manhattan) from BOTH ends of the bus pin window.
--own-keepout: ONE clock.keepouts_um entry (exact values, the test) that is this ring's own former band rect; it is not an obstacle of its
own band (the same rule cland_band_fit applies to a keepout equal to the band rect).  Recorded in the receipt.
Writes PLAN_OUT in the input's JSON form and PLAN_OUT.receipt.json (sha256 in / out, old row, new row, checks, why, UTC)."""
import argparse, copy, hashlib, json, os, sys, time


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 22), b""): h.update(c)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan_in"); ap.add_argument("out"); ap.add_argument("--type", required=True); ap.add_argument("--bus", required=True)
    ap.add_argument("--old-rects", required=True); ap.add_argument("--new-rects", required=True); ap.add_argument("--pin-window", required=True)
    ap.add_argument("--own-keepout"); ap.add_argument("--why", required=True)
    ap.add_argument("--tools", required=True); ap.add_argument("--sidecar", required=True); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    if os.path.exists(a.out): sys.exit("REFUSED: OUT exists")
    sys.path.insert(0, a.tools); sys.path.insert(0, a.tools + "/../..")
    import cland_band_fit as F
    import schema as S
    txt = open(a.plan_in).read(); raw = json.loads(txt); indented = txt[:200].count("\n") > 1
    t = raw["partition_types"][a.type]; lc = t["clock"]["landing_contract"]; b = lc["bands"][a.bus]
    old = json.loads(a.old_rects); new = [[float(v) for v in r] for r in json.loads(a.new_rects)]
    pw = [float(v) for v in a.pin_window.split(",")]
    err = []
    if b.get("rects_um") != old: err.append("row rects_um differs from --old-rects (the test): %s" % json.dumps(b.get("rects_um")))
    W, H = t["outline_um"]
    P = S.Plan(raw) if (raw.get("die") or {}).get("pg", {}).get("domains") and raw.get("partitions") else None
    side = json.load(open(a.sidecar))
    obs = F.obstacles(t, a.type, P, side, lc, a.bus)
    exempt = None
    if a.own_keepout:
        k = [float(v) for v in a.own_keepout.split(",")]
        if not any(all(abs(x - y) < 1e-6 for x, y in zip(k, q)) for q in t["clock"].get("keepouts_um", [])):
            err.append("--own-keepout %s is not a clock.keepouts_um entry (the test)" % k)
        halo = max(F.RT.CLEAR_UM, 8.64); exempt = [k[0] - halo, k[1] - halo, k[2] + halo, k[3] + halo]
        n0 = len(obs); obs = [o for o in obs if not all(abs(x - y) < 1e-6 for x, y in zip(o, exempt))]
        if len(obs) != n0 - 1: err.append("own keepout matched %d obstacles (expected 1)" % (n0 - len(obs)))
    hops = []
    for i, r in enumerate(new):
        if r[0] < F.MARGIN - 1e-6 or r[1] < F.MARGIN - 1e-6 or r[2] > W - F.MARGIN + 1e-6 or r[3] > H - F.MARGIN + 1e-6: err.append("rect %d outside the outline less %.2f" % (i, F.MARGIN))
        for v, g in ((r[0], F.SITE), (r[2], F.SITE), (r[1], F.ROW), (r[3], F.ROW)):
            q = (v - F.INSET) / g
            if abs(q - round(q)) > 1e-4: err.append("rect %d coordinate %.4f off the %.3f grid" % (i, v, g))
        hits = [o for o in obs if F.ov(r, o)]
        if hits: err.append("rect %d overlaps %d planning obstacle(s), first %s" % (i, len(hits), [round(v, 3) for v in hits[0]]))
        for j in range(i):
            if F.ov(r, new[j]): err.append("rect %d overlaps rect %d" % (i, j))
        hp = min(F.hop(r, (pw[0], pw[1])), F.hop(r, (pw[2], pw[3]))); hops.append(round(hp, 3))
        if hp > F.REACH: err.append("rect %d pin hop %.3f > %.2f" % (i, hp, F.REACH))
    tot = sum(F.area(r) for r in new); need = float(b.get("area_reserve_um2") or 0)
    if tot + 1e-6 < need: err.append("area %.1f < area_reserve_um2 %.1f" % (tot, need))
    if err:
        print("TOOLS-CLOSUREKV-BAND REFUSED:"); [print("  " + e) for e in err]; sys.exit(2)
    nb = copy.deepcopy(b); nb["rects_um"] = [[round(v, 4) for v in r] for r in new]; nb["rect_um"] = nb["rects_um"][0]
    nb["max_pin_to_band_hop_um"] = max(hops)
    nb["placement"] = "PROPOSED legal macro-free multi-rect band (%d rects); mapped anchoring pending" % len(new)
    nb["reband_from_rects_um"] = old
    nb["reband_event"] = "CLOSURE-KV 12-19: %d rects -> %d (area %.1f um2 >= reserve %.1f), pin window %s: %s" % (len(old), len(new), tot, need, pw, a.why)
    print("OK: %s %s rects %d -> %d, %s area %.1f (reserve %.1f) hops %s obstacles hit 0 of %d%s" % (a.type, a.bus, len(old), len(new), nb["rects_um"], tot, need, hops, len(obs), " (own keepout exempt)" if exempt else ""))
    if a.dry: print("DRY: nothing written"); return
    lc["bands"][a.bus] = nb
    with open(a.out, "w") as f:
        if indented: json.dump(raw, f, indent=1)
        else: json.dump(raw, f, separators=(",", ":"))
        if txt.endswith("\n"): f.write("\n")
    rec = dict(schema="opentallas.closurekv_band_receipt.v1", utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), plan_in=a.plan_in, sha256_in=sha(a.plan_in),
               out=a.out, sha256_out=sha(a.out), type=a.type, bus=a.bus, old_row=b, new_row=nb, pin_window=pw, own_keepout_exempt=exempt,
               obstacles_checked=len(obs), why=a.why)
    json.dump(rec, open(a.out + ".receipt.json", "w"), indent=1)
    print("WROTE", a.out, rec["sha256_out"][:16])


if __name__ == "__main__":
    main()
