#!/usr/bin/env python3
"""pg_reach_audit: STATIC audit of hard-macro supply-pin reach (PG-REACH-AUDIT 2026-12-05, COORD; measured case: S81 ot_s81sl_xrt1,
lepw_mu_C floorplan: OT_PG_MACRO_REACH STOP, 0 of 46 VDD pins viad).

gen_phys.core_pg_reach only asks whether a tile strap crosses a pin where no OBS is within CORE_PG_OBS_SPACE_UM of the crossing.
pdngen however drops a strap over any same-layer macro OBS, so the strap must reach the pin from outside the macro: the
strap lane (width + 2 x space) crossing the pin must be free of strap-layer OBS between the pin and one macro edge.  That is
the CORRIDOR test below.  It does not depend on the placement phase against the strap lattice (a lane of the needed width
exists or not), so it is a property of the LEF view; `phase_lanes` adds the placement-dependent count (lanes that sit on the
real strap lattice), which the earlier y-snap hypothesis used (measured: snapping gives no relief for xrt1).

  pg_reach_audit.py lef LEF [LEF...]                        per-view verdict
  pg_reach_audit.py plan PLAN.json [--root DIR] [--out F]   every type / macro of a die plan, grouped by master
"""
import argparse, collections, json, math, re, sys
from pathlib import Path

W_STRAP = {"M5": 0.12, "M6": 0.288, "M7": 0.288}      # tile strap widths (gen_phys.PDN)
SP = 0.024                                              # gen_phys.CORE_PG_OBS_SPACE_UM
UP = {"M4": "M5", "M5": "M6", "M6": "M7"}               # gen_phys.CORE_PG_UP
HORIZ = {"M4": True, "M5": False, "M6": True, "M7": False}


def _nums(s):
    return [float(v) for v in re.sub(r"\bMASK\s+\d+", " ", s).split() if re.match(r"^-?[\d.]+$", v)]


def parse_lef(text):
    """-> dict(size=(W,H), pins={'VDD': {layer: [rect]}, 'VSS': ...}, obs={layer: [rect]}) ; polygons are not expanded (RECT only)"""
    size = re.search(r"\bSIZE\s+([\d.]+)\s+BY\s+([\d.]+)", text)
    out = dict(size=(float(size[1]), float(size[2])) if size else (0.0, 0.0), pins={}, obs=collections.defaultdict(list))
    for pin in ("VDD", "VSS"):
        blk = re.search(r"\bPIN\s+" + pin + r"\b(.*?)\bEND\s+" + pin + r"\b", text, re.S)
        d = collections.defaultdict(list)
        lay = None
        for m in re.finditer(r"\b(LAYER|RECT)\b([^;]*);", blk[1] if blk else ""):
            if m[1] == "LAYER":
                lay = m[2].split()[0]
            elif lay:
                d[lay].append(tuple(_nums(m[2])[:4]))
        out["pins"][pin] = dict(d)
    for blk in re.findall(r"^\s*OBS\b(.*?)^\s*END\s*$", text, re.S | re.M):
        lay = None
        for m in re.finditer(r"\b(LAYER|RECT)\b([^;]*);", blk):
            if m[1] == "LAYER":
                lay = m[2].split()[0]
            elif lay:
                out["obs"][lay].append(tuple(_nums(m[2])[:4]))
    return out


def connect_layers(view):
    """(pin layer, strap layer) as gen_phys.core_pg_connect_layer: highest PG pin layer with a strap layer above it; None if none"""
    pick = []
    for pin in ("VDD", "VSS"):
        ok = sorted((l for l in view["pins"][pin] if l in UP), key=lambda l: int(l[1:]))
        if not ok:
            return None
        pick.append(ok[-1])
    return (pick[0], UP[pick[0]]) if pick[0] == pick[1] else None


def _merge(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1] + 1e-9:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def _free(blocked, lo, hi, need):
    """True when some sub-interval of [lo, hi] of length >= need... is not covered by merged `blocked`"""
    cur = lo
    for a, b in blocked:
        if b <= cur:
            continue
        if a - cur >= need - 1e-9:
            return True
        cur = max(cur, b)
        if cur >= hi:
            return False
    return hi - cur >= need - 1e-9


def corridor(view, lo, hi, pin):
    """-> (reached, total): pin shapes of `pin` on layer `lo` with a strap-layer corridor to a macro edge.  A pin shape counts when a
    lane of the strap width + 2 x SP, inside the pin's extent across the strap, is free of `hi` OBS from the pin across the strap
    axis out to one macro edge (strap runs along x for horizontal hi layers).  The lane must also cover the least via run."""
    Wm, Hm = view["size"]
    horiz = HORIZ[hi]
    need = W_STRAP[hi] + 2 * SP
    obs = view["obs"].get(hi, [])
    shapes = view["pins"][pin].get(lo, [])
    got = 0
    for a, b, c, d in shapes:
        # lane coordinate u (across the strap), run coordinate v (along the strap)
        (u0, u1, v0, v1) = (b, d, a, c) if horiz else (a, c, b, d)
        L = Wm if horiz else Hm
        ok = False
        for r0, r1 in ((0.0, v1), (v0, L)):          # corridor to the low edge / to the high edge, through the pin
            blk = []
            for o in obs:
                ou0, ou1, ov0, ov1 = (o[1], o[3], o[0], o[2]) if horiz else (o[0], o[2], o[1], o[3])
                if ov0 < r1 - 1e-9 and ov1 > r0 + 1e-9:
                    blk.append((ou0 - SP, ou1 + SP))
            if _free(_merge(blk), u0 - W_STRAP[hi] / 2, u1 + W_STRAP[hi] / 2, need - 2 * SP if False else need):
                ok = True
                break
        got += ok
    return got, len(shapes)


def free_lanes(view, lo, hi):
    """full-width free lanes of the strap layer inside the pin extent across the strap: [(u0, u1)] gaps (>= strap width + 2 x SP) of the
    merged `hi` OBS projection that overlap the pins' extent.  A strap sitting in such a gap crosses the macro without meeting OBS, so
    pdngen keeps it whole and it vias onto every pin it crosses."""
    horiz = HORIZ[hi]
    need = W_STRAP[hi] + 2 * SP
    ext = [(b, d) if horiz else (a, c) for pin in ("VDD", "VSS") for a, b, c, d in view["pins"][pin].get(lo, [])]
    if not ext:
        return [], 0.0
    e0, e1 = min(x[0] for x in ext), max(x[1] for x in ext)
    blk = _merge([((o[1], o[3]) if horiz else (o[0], o[2])) for o in view["obs"].get(hi, [])])
    gaps, cur = [], e0
    for a, b in blk:
        if b <= cur:
            continue
        if a - cur >= need - 1e-9:
            gaps.append((cur, min(a, e1)))
        cur = max(cur, b)
        if cur >= e1:
            break
    if e1 - cur >= need - 1e-9:
        gaps.append((cur, e1))
    return [g for g in gaps if g[1] > g[0]], e1 - e0


def audit_view(view):
    """per-view verdict.  OK: no strap-layer OBS, or free full-width lanes at least every other strap pitch inside the pin extent;
    PARTIAL: some free lane, fewer; UNREACHABLE: strap-layer OBS and no free full-width lane (every strap lane is cut: measured
    xrt1 = 0 of 46 VDD pins viad)."""
    cl = connect_layers(view)
    if cl is None:
        return dict(verdict="NO_CONNECT_LAYER")
    lo, hi = cl
    rec = dict(pin_layer=lo, strap_layer=hi, obs_on_strap_layer=len(view["obs"].get(hi, [])),
               pin_shapes=sum(len(view["pins"][p].get(lo, [])) for p in ("VDD", "VSS")))
    if not rec["obs_on_strap_layer"]:
        rec.update(free_lanes=None, verdict="OK")
        return rec
    gaps, ext = free_lanes(view, lo, hi)
    rec["free_lanes"] = len(gaps)
    rec["pin_extent_um"] = round(ext, 3)
    want = max(1, int(ext // (2 * 4.32)))
    # calibration (real pdngen, kit strap recipe, floorplan-only harness / kit DBs): 0 lanes ot_s81sl_xrt1 -> VDD 0 of 46 viad;
    # 1 lane ot_s81sl_xrt3 -> VDD 0, VSS 1-2 of 46; 10 lanes ot_v41_bf_col3_c -> 46/46 rails (S81-COL3-PDN) = connected
    rec["verdict"] = ("UNREACHABLE" if not gaps else "MARGINAL" if len(gaps) < MARGINAL_LANES
                      else "OK" if len(gaps) >= want else "PARTIAL")
    if rec["verdict"] in ("UNREACHABLE", "MARGINAL"):
        rec.update(jog_sites=jog_sites(view, lo, hi), jog=jog_status(view, lo, hi, rec["obs_on_strap_layer"]))
    return rec


MARGINAL_LANES = 4
JOG_MIN_M6OBS = 1000        # pg_macro_jog.tcl OT_PG_JOG_MIN_M6OBS default (S81-DSDV-REP)
JOG_WIN = 2 * 0.144 + 2 * 0.12 + 0.06     # jog M6 height + 2 x spacing 0.12 + 2 x 0.03 slack (pg_macro_jog.tcl HW / SP)
JOG_RUN = 4.4                              # the jog runs from the pin to the nearest same-net M7 strap (<= 1 M7 pitch / 2)


def jog_sites(view, lo, hi):
    """(pin shapes with an OBS-free jog window, pin shapes): a window JOG_WIN high and JOG_RUN either side of the pin centre, free of
    `hi` OBS, inside the pin extent along the strap-crossing axis (the M5 -> M6 jog -> M7 recipe of pg_macro_jog.tcl)"""
    horiz = HORIZ[hi]
    got = tot = 0
    obs = view["obs"].get(hi, [])
    for pin in ("VDD", "VSS"):
        for a, b, c, d in view["pins"][pin].get(lo, []):
            tot += 1
            u0, u1, v = (b, d, (a + c) / 2) if horiz else (a, c, (b + d) / 2)
            blk = _merge([((o[1], o[3]) if horiz else (o[0], o[2])) for o in obs
                          if (o[0] < v + JOG_RUN and o[2] > v - JOG_RUN if horiz else o[1] < v + JOG_RUN and o[3] > v - JOG_RUN)])
            got += _free(blk, u0, u1, JOG_WIN)
    return got, tot


def jog_status(view, lo, hi, nobs):
    """how pg_macro_jog.tcl treats the view: 'applies' | 'below_min_m6obs' (set OT_PG_JOG_MIN_M6OBS=1) | 'no_site' (no free window: macro view
    must change) | 'not_m5_only' (the jog only handles views with PG pins on M5 alone)"""
    if {l for p in ("VDD", "VSS") for l in view["pins"][p]} != {"M5"}:
        return "not_m5_only"
    got, tot = jog_sites(view, lo, hi)
    if not got:
        return "no_site"
    return "applies" if nobs >= JOG_MIN_M6OBS else "below_min_m6obs"


def phase_lanes(view, offset_um, y_origin, pitch=4.32, strap_off=1.968, ll=4.32):
    """placement-dependent: number of strap lattice lanes (centre inside the macro) that are free of `hi` OBS over the full macro
    width; used to show whether snapping a macro origin could help (xrt1: no)."""
    cl = connect_layers(view)
    lo, hi = cl
    Wm, Hm = view["size"]
    blk = _merge([(o[1] - SP, o[3] + SP) for o in view["obs"].get(hi, [])])
    n = 0
    k = math.floor((y_origin - ll - strap_off) / pitch)
    while True:
        yc = ll + strap_off + k * pitch - y_origin + offset_um
        k += 1
        if yc - W_STRAP[hi] / 2 > Hm:
            break
        if yc < 0:
            continue
        if _free(blk, yc - W_STRAP[hi] / 2, yc + W_STRAP[hi] / 2, W_STRAP[hi]):
            n += 1
    return n


def audit_plan(plan_path, root=None, tools=None):
    """every placed hard macro of every partition type of a die plan -> dict(masters={master: rec}, types={type: [bad insts]}, unresolved=[lef])
    master rec: view verdict + the instances (type, inst) + n_inst (placed instances x partitions of the type) + die family"""
    sys.path.insert(0, str(tools or Path(__file__).resolve().parent))
    import cores as C
    import gen_phys as GP
    import schema as S
    raw = json.loads(Path(plan_path).read_text())
    P = S.Plan(raw, Path(plan_path))
    npart = collections.Counter(p["type"] for p in P.parts.values())
    cache, masters, unresolved = {}, {}, set()
    for tn in sorted(P.types):
        try:
            macros = GP.type_macros(P, tn)
        except (ValueError, KeyError, TypeError):
            continue
        try:
            phy = {i for d in GP.phy_pg_domains(P, tn) for i in d[4]}       # VDDPHY region grid lands these
        except (ValueError, KeyError, TypeError):
            phy = set()
        for inst, mod, lef, _lib, x, y, orient in macros:
            if inst in phy:
                continue
            f = None
            for cand in (C.resolve(lef, root), Path(plan_path).parent / lef):
                if Path(cand).is_file():
                    f = Path(cand)
                    break
            if f is None:
                unresolved.add(lef)
                continue
            if str(f) not in cache:
                try:
                    mode = GP.core_pg_mode(f)[0]
                except ValueError:
                    mode = "none"
                v = audit_view(parse_lef(f.read_text(errors="replace")))
                v["mode"] = mode                  # 'publish' = M7 pins land on the die M8 grid: tile strap OBS is not the judge
                if mode == "publish" and v.get("verdict") in ("UNREACHABLE", "MARGINAL", "PARTIAL"):
                    v["verdict"] = "PUBLISH_" + v["verdict"]
                cache[str(f)] = v
            rec = masters.setdefault(mod, dict(lef=str(f), view=cache[str(f)], types=collections.Counter(), n_inst=0))
            rec["types"][tn] += 1
            rec["n_inst"] += max(npart[tn], 1)
    return dict(plan=str(plan_path), masters=masters, unresolved=sorted(unresolved), parts=dict(npart))


def carve_pg_windows(text, y_origin, layer="M6", band=0.84, pitch=4.32, ll=4.32, strap_off=1.968, pair=0.384):
    """patched copy of a LEF view: every `layer` OBS RECT is cut by full-width PG access bands, one per tile strap pair (VSS strap
    centre ll + strap_off + k x pitch, VDD strap `pair` above it), `band` um high and centred on the pair, in the macro frame of a macro
    whose origin sits at y_origin.  For a blanket OBS this gives the macro an M6 window per strap pair, so pdngen keeps the straps whole
    and vias the M5 pins.  The macro's own routing must be re-checked against the windows (a real fix is a view regeneration with the
    windows reserved); this is the abstract-level equivalent.  Only strap lattices of the placement in y_origin are served: a view
    placed off that phase needs a wider `band` (the windows then cover `band` of every `pitch`)."""
    m = re.search(r"^\s*OBS\b", text, re.M)
    if not m:
        return text
    H = parse_lef(text)["size"][1]
    bands, k = [], math.floor((y_origin - ll - strap_off) / pitch) - 1
    while True:
        c = ll + strap_off + pair / 2 + k * pitch - y_origin
        k += 1
        if c - band / 2 > H:
            break
        bands.append((c - band / 2, c + band / 2))
    out, lay = [], None
    for ln in text[m.start():].splitlines():
        s = ln.split()
        if s[:1] == ["LAYER"]:
            lay = s[1]
        if s[:1] == ["RECT"] and lay == layer and len(s) >= 5:
            pieces = [tuple(map(float, s[1:5]))]
            for lo, hi in bands:
                nxt = []
                for x0, y0, x1, y1 in pieces:
                    if y1 <= lo or y0 >= hi:
                        nxt.append((x0, y0, x1, y1))
                        continue
                    if y0 < lo:
                        nxt.append((x0, y0, x1, lo))
                    if y1 > hi:
                        nxt.append((x0, hi, x1, y1))
                pieces = nxt
            out += ["      RECT %.4f %.4f %.4f %.4f ;" % p for p in pieces]
        else:
            out.append(ln)
    return text[:m.start()] + "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("lef"); a.add_argument("lefs", nargs="+")
    c = sub.add_parser("carve"); c.add_argument("lef"); c.add_argument("out"); c.add_argument("y_origin", type=float)
    c.add_argument("--band", type=float, default=0.84)
    b = sub.add_parser("plan"); b.add_argument("plan"); b.add_argument("--root"); b.add_argument("--out")
    a = ap.parse_args(argv)
    if a.cmd == "lef":
        for f in a.lefs:
            print(Path(f).name, json.dumps(audit_view(parse_lef(Path(f).read_text(errors="replace")))))
        return 0
    if a.cmd == "carve":
        txt = carve_pg_windows(Path(a.lef).read_text(errors="replace"), a.y_origin, band=a.band)
        Path(a.out).write_text(txt)
        print(json.dumps(audit_view(parse_lef(txt))))
        return 0
    res = audit_plan(a.plan, a.root)
    bad = {m: r for m, r in res["masters"].items() if r["view"].get("verdict") in ("UNREACHABLE", "MARGINAL", "PUBLISH_UNREACHABLE", "PUBLISH_MARGINAL")}
    print(f"PG-REACH-AUDIT {a.plan}: {len(res['masters'])} master(s), {sum(r['n_inst'] for r in res['masters'].values())} instances, "
          f"{len(res['unresolved'])} LEF(s) unresolved; {len(bad)} master(s) at risk")
    for m, r in sorted(bad.items(), key=lambda kv: -kv[1]["n_inst"]):
        print(f"  {r['view']['verdict']:19s} {m}: {r['n_inst']} inst, {len(r['types'])} type(s) ({', '.join(sorted(r['types'])[:4])}); "
              f"{r['view']['strap_layer']} OBS {r['view']['obs_on_strap_layer']}, free lanes {r['view']['free_lanes']}, jog {r['view'].get('jog')}")
    if a.out:
        for r in res["masters"].values():
            r["types"] = dict(r["types"])
        Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
