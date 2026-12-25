#!/usr/bin/env python3
"""die_pg_domains_check: power proof of a die supply net that is split into islands (one per die.pg.domains region, e.g. S81 VDDPHY).

check_power_grid expects ONE connected net, so it reports every region but one as unconnected.  This check is geometric:
  nodes      the net's die special shapes and vias, and the M7 rects of the block supply pins on the net
  edges      shapes on a shared layer that overlap or abut along an edge (a corner touch does not connect)
  fed        a component that holds a die terminal (BPin) shape
PASS only when
  1. every die metal / via shape of the net is in a fed component,
  2. every instance with a pin of the net has at least one pin rect in a fed component,
  3. a pin rect that is not in a fed component is accepted only for an instance named in PG_BLOCK_CONNECTED (its block database
     passed check_power_grid on the net, so the block joins its own pin rects),
  4. every domain region of the net holds at least one block pin rect (a region without one means a block view without the pin).
A block's own metal is otherwise never assumed to join pin rects.  NOT checked: IR / EM, the bumps behind the die terminals.

  PG_DB=die_pg.odb PG_NET=VDDPHY PG_PLAN=plan.json [PG_BLOCK_CONNECTED=a,b] [PG_OUT_JSON=r.json] openroad -no_init -python -exit die_pg_domains_check.py
Everything above main() is pure geometry, importable without odb (test_die_pg_domains_check.py)."""
import collections
import json
import os

VIA_LAYERS = {"VIA78": (7, 8), "VIA89": (8, 9), "VIAM9_M10": (9, 10), "VIAM10_M11": (10, 11), "VIAM11_M12": (11, 12),
              "VIAM12_M13": (12, 13), "VIAM13_M14": (13, 14)}
CELL = 20000


def touches(a, b):
    ox, oy = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    return ox >= 0 and oy >= 0 and (ox > 0 or oy > 0)


def check(shapes, pins, terms, regions, block_connected=()):
    """shapes [(layers tuple, rect)] die metal / vias; pins [(instance, rect)] block M7 pin rects; terms [(layer, rect)];
    regions [(name, rect)] -> dict(verdict, reasons, counts)"""
    nodes = [(ls, r) for ls, r in shapes] + [((7,), r) for _i, r in pins]
    par = list(range(len(nodes)))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    grid = collections.defaultdict(list)

    def cells(r):
        return [(x, y) for x in range(r[0] // CELL, r[2] // CELL + 1) for y in range(r[1] // CELL, r[3] // CELL + 1)]
    for k, (ls, r) in enumerate(nodes):
        for lay in ls:
            for c in cells(r):
                for j in grid[lay, c]:
                    if touches(r, nodes[j][1]):
                        a, b = find(k), find(j)
                        if a != b:
                            par[a] = b
                grid[lay, c].append(k)
    fed = set()
    for lay, r in terms:
        for c in cells(r):
            for j in grid.get((lay, c), ()):
                if touches(r, nodes[j][1]):
                    fed.add(find(j))
    n = len(shapes)
    dead_die = sum(1 for k in range(n) if find(k) not in fed)
    per = collections.defaultdict(lambda: [0, 0])                  # instance -> [fed rects, unfed rects]
    for i, (name, _r) in enumerate(pins):
        per[name][0 if find(n + i) in fed else 1] += 1
    unfed_inst = sorted(i for i, (ok, _bad) in per.items() if not ok)
    unproven = sorted(i for i, (_ok, bad) in per.items() if bad and i not in block_connected)
    empty = sorted(name for name, g in regions
                   if not any(g[0] <= (r[0] + r[2]) // 2 <= g[2] and g[1] <= (r[1] + r[3]) // 2 <= g[3] for _i, r in pins))
    reasons = []
    if not terms:
        reasons.append("the net has no die terminal")
    if not pins:
        reasons.append("no block pin on the net")
    if dead_die:
        reasons.append("%d die shapes not connected to a die terminal" % dead_die)
    if unfed_inst:
        reasons.append("%d instances without any fed pin rect: %s" % (len(unfed_inst), unfed_inst[:6]))
    if unproven:
        reasons.append("%d instances with unfed pin rects and no block-level proof: %s" % (len(unproven), unproven[:8]))
    if empty:
        reasons.append("%d domain regions without any block pin of the net: %s" % (len(empty), empty[:8]))
    return dict(verdict="FAIL" if reasons else "PASS", reasons=reasons,
                counts=dict(die_shapes=n, die_shapes_unfed=dead_die, pin_rects=len(pins), instances=len(per),
                            pin_rects_unfed=sum(v[1] for v in per.values()), regions=len(regions), regions_without_pin=len(empty),
                            fed_components=len(fed)))


def place(orient, x, y, w, h, r):
    a, b, c, d = r
    if orient in ("MY", "R180"):
        a, c = w - c, w - a
    if orient in ("MX", "R180"):
        b, d = h - d, h - b
    if orient not in ("R0", "MY", "MX", "R180"):
        raise ValueError("orientation %s not handled" % orient)
    return (x + a, y + b, x + c, y + d)


def main(env=os.environ):
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, env["PG_DB"])
    block = db.getChip().getBlock()
    name = env.get("PG_NET", "VDDPHY")
    net = block.findNet(name)
    shapes, unknown = [], collections.Counter()
    for sw in net.getSWires():
        for s in sw.getWires():
            r = (s.xMin(), s.yMin(), s.xMax(), s.yMax())
            if s.isVia():
                v = (s.getBlockVia() or s.getTechVia()).getName()
                if v in VIA_LAYERS:
                    shapes.append((VIA_LAYERS[v], r))
                else:
                    unknown[v] += 1
            else:
                shapes.append(((int(s.getTechLayer().getName()[1:]),), r))
    pins = []
    for it in net.getITerms():
        i = it.getInst()
        m, (x, y) = i.getMaster(), i.getLocation()
        for mp in it.getMTerm().getMPins():
            for g in mp.getGeometry():
                if g.getTechLayer() is not None and g.getTechLayer().getName() == "M7":
                    pins.append((i.getName(), place(i.getOrient(), x, y, m.getWidth(), m.getHeight(),
                                                    (g.xMin(), g.yMin(), g.xMax(), g.yMax()))))
    terms = [(int(g.getTechLayer().getName()[1:]), (g.xMin(), g.yMin(), g.xMax(), g.yMax()))
             for bt in net.getBTerms() for bp in bt.getBPins() for g in bp.getBoxes()]
    plan = json.load(open(env["PG_PLAN"]))
    dbu = block.getDbUnitsPerMicron()
    regions = [(d.get("name", str(k)), tuple(int(round(v * dbu)) for v in d["rect_um"]))
               for k, d in enumerate(plan["die"]["pg"]["domains"]) if name in d.get("nets", ())]
    res = check(shapes, pins, terms, regions, set(filter(None, env.get("PG_BLOCK_CONNECTED", "").split(","))))
    if unknown:
        res["verdict"] = "FAIL"
        res["reasons"].append("unknown vias: %s" % dict(unknown))
    res.update(schema="opentallas.die_pg_domains_check.v1", net=name, db=env["PG_DB"])
    if env.get("PG_OUT_JSON"):
        json.dump(res, open(env["PG_OUT_JSON"], "w"), indent=1)
    print("DIE_PG_DOMAINS", res["verdict"], name, json.dumps(res["counts"]), "; ".join(res["reasons"]), flush=True)
    if res["verdict"] != "PASS":
        os._exit(1)                         # `openroad -python -exit` swallows SystemExit


if os.environ.get("PG_DB") and __name__ in ("__main__", "builtins"):
    main()
