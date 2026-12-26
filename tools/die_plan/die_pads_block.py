#!/usr/bin/env python3
"""die_pads_block: are the pads the die needs over a block (power via-stack sites, clock / reset pads) blocked in its DATABASE?

DIE-S81-A 12-25 (COORD): kits of the stack13 generator block these pads in pdn.tcl ("STACK13 keepout").  Databases built before that have
no such blockage; leaf t1 (291 power + 5 clock wires), leaf t15 and eng t1 were routed through the pads, and a reroute repeats it.
The pads come from odb_short_scan.die_pads_of, the rule the sign-off scan uses, never from a plan or a kit file.

  DPB_ODB=x.odb DPB_JSON=out.json [DPB_TOP=M11] openroad -no_init -python -exit die_pads_block.py              check
  ... DPB_MODE=add DPB_ODB_OUT=y.odb [DPB_NETS=nets.tsv] [DPB_SPACE_UM=0.04]                                   add what is missing
  DPB_ODB=parent.odb DPB_MODE=list DPB_CORE=<instance or master> DPB_LIST=die_pads_parent.tsv openroad ...       the parent's pads over one core
  python3 -I die_pads_block.py gate KIT DB.odb      the kit gate before detailed route (grt183_make.sh): exit 0 go on, 3 hold

Verdict (JSON "state"): blocked | not blocked | not judged.  "not judged" (no power site or no tap pad found, unreadable database) is never
a pass.  add: writes a NEW database with one obstruction per missing pad and layer; DPB_NETS lists the nets whose wires are already in a
pad ("overlap") or closer to it than DPB_SPACE_UM ("spacing"); they must be rerouted: a blockage does not move an existing wire.  Remove nothing after the route: the die still needs the pads.

A core inside a block has no power straps or tap pins of its own.  Its pads belong to the parent and come from a list (DIE-PADS 12-25, COORD for S81
core E).  Three files beside config.mk; without the first one nothing changes:
  die_pads_parent.json       {"schema": "die_pads_parent.v1", "list_sha256": .., "parent_db_sha256": .., "row_sha256": ..}
  die_pads_parent.tsv        written by DPB_MODE=list: the pads in the PARENT's frame; its head has the parent's sha and the core's place in that database
  die_pads_parent_row.json   the core's hard_cores row of the die plan (module, origin_um, track_offset_um, orient, outline_um)
The pads are moved into the core's frame, clipped to its outline and judged with the core's own ones.  Anything that does not fit is "not judged"."""
import hashlib
import json
import os
import re
import subprocess
import sys

LAYERS = ("M8", "M9", "M10", "M11")
RULE = "die_pads_block.v1: every pad of odb_short_scan.die_pads_of inside a routing obstruction on M8 up to the top signal layer"
BIN = 2000
HOLD, OK = 3, 0
PARENT, PARENT_LIST, PARENT_ROW = "die_pads_parent.json", "die_pads_parent.tsv", "die_pads_parent_row.json"
PARENT_SCHEMA, LIST_SCHEMA = "die_pads_parent.v1", "die_pads_parent_list.v1"
ACCEPT_ENV = "OT_ALLOW_DIE_PADS_UNBLOCKED"      # = a reason, in the launch environment


def layers_to(top):
    """the pad layers a block with this top signal layer can put a wire on ([] below M8: nothing to block)"""
    m = re.fullmatch(r"M(\d+)", str(top or ""))
    if not m:
        raise ValueError("top layer %r is not a metal layer" % (top,))
    return [x for x in LAYERS if int(x[1:]) <= int(m[1])]


def present(layers, absent):
    """a layer that the database's technology does not have cannot carry a wire, so no pad can be hit there; without M8 the technology is not one this
    check knows"""
    if "M8" in absent:
        raise SystemExit("DIE-PADS not judged: the technology of the database has no layer M8")
    return [x for x in layers if x not in absent]


def _bins(b, grow=0):
    for i in range((b[0] - grow) // BIN, (b[2] + grow) // BIN + 1):
        for j in range((b[1] - grow) // BIN, (b[3] + grow) // BIN + 1):
            yield i, j


def missing(pads, obs, layers):
    """{layer: [pad]}: pads (x0, y0, x1, y1, ...) that no single obstruction (x0, y0, x1, y1) of that layer contains"""
    out = {}
    for ly in layers:
        idx = {}
        for b in obs.get(ly, ()):
            for k in _bins(b):
                idx.setdefault(k, []).append(b)
        out[ly] = [p for p in pads if not any(b[0] <= p[0] and b[1] <= p[1] and b[2] >= p[2] and b[3] >= p[3]
                                              for b in idx.get((p[0] // BIN, p[1] // BIN), ()))]
    return out


def verdict(pads, miss, layers):
    """-> (state, reason).  A block without power sites or without tap pads was not examined, so it is not clean."""
    n_pg = sum(p[4] == "pg" for p in pads)
    n_tap = len(pads) - n_pg
    if not layers:
        return "blocked", "top signal layer below M8: no block wire can reach a die pad"
    if not n_pg or not n_tap:
        return "not judged", "found %d power sites and %d clock / reset pads: nothing to compare" % (n_pg, n_tap)
    bad = {ly: len(m) for ly, m in miss.items() if m}
    if bad:
        return "not blocked", "pads without a blockage: " + ", ".join("%s %d of %d" % (ly, n, len(pads)) for ly, n in bad.items())
    return "blocked", "all %d pads blocked on %s" % (len(pads), " ".join(layers))


def into_core(box, place, orient, size):
    """a box of the parent's frame in the frame of a core of this size whose placed box starts at place"""
    x0, y0, x1, y1 = box[0] - place[0], box[1] - place[1], box[2] - place[0], box[3] - place[1]
    if orient not in ("R0", "R180", "MX", "MY"):
        raise ValueError("orientation %r: only R0, R180, MX and MY are supported" % (orient,))
    if orient in ("R180", "MY"):
        x0, x1 = size[0] - x1, size[0] - x0
    if orient in ("R180", "MX"):
        y0, y1 = size[1] - y1, size[1] - y0
    return x0, y0, x1, y1


def _sha_bytes(path, want, what):
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        raise ValueError("%s has sha256 %s, %s names %s" % (what, got[:12], PARENT, str(want)[:12]))
    return data


def parent_pads(decl, master, die, dbu):
    """-> ([pad in the core's frame, clipped to its outline], text for the gate's line).  ValueError when the list does not belong to this core, the
    declared parent database or the plan's place of the core."""
    kit = os.path.dirname(os.path.abspath(decl))
    d = json.load(open(decl))
    if d.get("schema") != PARENT_SCHEMA:
        raise ValueError("%s: schema %r" % (PARENT, d.get("schema")))
    lines = _sha_bytes(os.path.join(kit, PARENT_LIST), d.get("list_sha256"), PARENT_LIST).decode().splitlines()
    row = json.loads(_sha_bytes(os.path.join(kit, PARENT_ROW), d.get("row_sha256"), PARENT_ROW))
    if not lines or not lines[0].startswith("#"):
        raise ValueError("%s has no head line" % PARENT_LIST)
    h = json.loads(lines[0][1:])
    if h.get("schema") != LIST_SCHEMA:
        raise ValueError("%s: schema %r" % (PARENT_LIST, h.get("schema")))
    if not re.fullmatch("[0-9a-f]{64}", str(h["parent_db_sha256"])) or h["parent_db_sha256"] != d.get("parent_db_sha256"):
        raise ValueError("the list was read from parent database %s, %s names %s" % (str(h["parent_db_sha256"])[:12], PARENT, str(d.get("parent_db_sha256"))[:12]))
    if not master == h["master"] == row["module"]:
        raise ValueError("the list is for core %s, the plan row for %s, this database is %s" % (h["master"], row["module"], master))
    size = [die[2] - die[0], die[3] - die[1]]
    if list(die[:2]) != [0, 0] or h["dbu"] != dbu or not size == h["size"] == [int(round(v * dbu)) for v in row["outline_um"]]:
        raise ValueError("outline: this database %s, list %s, plan row %s um" % (list(die), h["size"], row["outline_um"]))
    want = [int(round((a + b) * dbu)) for a, b in zip(row["origin_um"], row["track_offset_um"])]
    if h["place"] != want or h["orient"] != row["orient"]:
        raise ValueError("the core lies at %s %s in the parent database, at %s %s in the plan row" % (h["place"], h["orient"], want, row["orient"]))
    pads = []
    for x in lines[1:]:
        c = x.split("\t")
        b = into_core([int(v) for v in c[:4]], h["place"], h["orient"], size)
        b = (max(b[0], 0), max(b[1], 0), min(b[2], size[0]), min(b[3], size[1]))
        if b[0] >= b[2] or b[1] >= b[3] or c[4] not in ("pg", "tap"):
            raise ValueError("line %r of the list is no pad over the core" % x)
        pads.append(b + (c[4], None, c[6] or None))        # the parent's net name says nothing about the core's nets
    if not pads or len(pads) != h["pads"]:
        raise ValueError("the list holds %d pads, its head says %s" % (len(pads), h["pads"]))
    return pads, "%d pads of parent database %s, core %s at %s %s" % (len(pads), h["parent_db_sha256"][:12], h["inst"], ",".join("%.3f" % (v / float(dbu))
                                                                      for v in h["place"]), h["orient"])


def write_list(block, pads, db_sha, core, dst):
    """the parent's pads over one core -> the list file.  core: the instance's name, or a master that is placed once"""
    hit = [i for i in block.getInsts() if core in (i.getName(), i.getMaster().getName())]
    if len(hit) != 1:
        raise SystemExit("DIE-PADS list refused: %d instances match %r" % (len(hit), core))
    if os.path.exists(dst):
        raise SystemExit("DIE-PADS list refused: %s exists" % dst)
    q = hit[0].getBBox()
    x0, y0, x1, y1 = q.xMin(), q.yMin(), q.xMax(), q.yMax()
    over = [p for p in pads if p[0] < x1 and p[2] > x0 and p[1] < y1 and p[3] > y0]
    if not over:
        raise SystemExit("DIE-PADS list refused: none of the parent's %d pads lies over %s" % (len(pads), core))
    head = dict(schema=LIST_SCHEMA, rule=RULE, parent_design=block.getName(), parent_db_sha256=db_sha, inst=hit[0].getName(), master=hit[0].getMaster().getName(),
                orient=str(hit[0].getOrient()), place=[x0, y0], size=[x1 - x0, y1 - y0], dbu=block.getDefUnits(), pads=len(over), pads_parent=len(pads))
    with open(dst + ".part", "w") as g:
        g.write("#" + json.dumps(head) + "\n")
        g.writelines("\t".join([str(v) for v in p[:4]] + [p[4], p[5] or "", p[6] or ""]) + "\n" for p in over)
    os.replace(dst + ".part", dst)
    print("DIE-PADS list: %d of the parent's %d pads lie over %s at %s %s" % (len(over), len(pads), head["inst"], head["place"], head["orient"]))


def crossing(shapes, pads, space=0):
    """[(net, layer, pad, "overlap" | "spacing")] for wire shapes (net, layer, box) of another net that overlap a pad or come closer than space"""
    idx = {}
    for p in pads:
        for k in _bins(p, space):
            idx.setdefault(k, []).append(p)
    out = []
    for net, ly, b in shapes:
        seen = set()
        for k in _bins(b):
            for p in idx.get(k, ()):
                if p[:4] in seen or p[5] == net:
                    continue
                dx, dy = max(p[0] - b[2], b[0] - p[2]), max(p[1] - b[3], b[1] - p[3])
                if dx < 0 and dy < 0:
                    kind = "overlap"
                elif max(dx, dy) < space and not (dx > 0 and dy > 0 and dx * dx + dy * dy >= space * space):
                    kind = "spacing"
                else:
                    continue
                seen.add(p[:4])
                out.append((net, ly, p, kind))
    return out


def _wires(block, layers):
    """signal wire boxes on the pad layers, vias included"""
    import odb
    for net in block.getNets():
        w = net.getWire()
        if w is None or net.getSigType() in ("POWER", "GROUND"):
            continue
        it = odb.dbWirePathItr()
        path, shape = odb.dbWirePath(), odb.dbWirePathShape()
        it.begin(w)
        while it.getNextPath(path):
            while it.getNextShape(shape):
                s = shape.shape
                if s.isVia():
                    v = s.getTechVia() or s.getVia()
                    x, y = s.getViaXY()
                    for b in (v.getBoxes() if v is not None else ()):
                        ly = b.getTechLayer()
                        if ly is not None and ly.getName() in layers:
                            yield net.getName(), ly.getName(), (x + b.xMin(), y + b.yMin(), x + b.xMax(), y + b.yMax())
                elif s.getTechLayer().getName() in layers:
                    yield net.getName(), s.getTechLayer().getName(), (s.xMin(), s.yMin(), s.xMax(), s.yMax())


def run(env=os.environ):
    """inside openroad -python"""
    import odb
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import odb_short_scan
    src, mode = env["DPB_ODB"], env.get("DPB_MODE", "check")
    layers = layers_to(env.get("DPB_TOP", "M11"))
    if mode not in ("check", "add", "list"):
        raise SystemExit("DIE-PADS unknown DPB_MODE %r" % mode)
    db = odb.dbDatabase.create()
    odb.read_db(db, src)
    block = db.getChip().getBlock()
    tech = db.getTech()
    absent = [ly for ly in layers if tech.findLayer(ly) is None]
    layers = present(layers, absent)
    pads = odb_short_scan.die_pads_of(block)
    if mode == "list":
        h = hashlib.sha256()
        with open(src, "rb") as g:
            for part in iter(lambda: g.read(1 << 22), b""):
                h.update(part)
        return write_list(block, pads, h.hexdigest(), env["DPB_CORE"], env["DPB_LIST"])
    parent = None
    if env.get("DPB_PARENT"):
        die = block.getDieArea()
        try:
            more, parent = parent_pads(env["DPB_PARENT"], block.getName(), (die.xMin(), die.yMin(), die.xMax(), die.yMax()), block.getDefUnits())
            pads = pads + more
        except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError) as e:
            parent = "%s: %s" % (type(e).__name__, e)
            pads = None
    obs = {}
    for o in block.getObstructions():
        b = o.getBBox()
        ly = b.getTechLayer()
        if ly is not None and ly.getName() in layers:
            obs.setdefault(ly.getName(), []).append((b.xMin(), b.yMin(), b.xMax(), b.yMax()))
    if pads is None:
        pads, miss, state, why = [], {}, "not judged", "the parent's pad list cannot be used: " + parent
    else:
        miss = missing(pads, obs, layers)
        state, why = verdict(pads, miss, layers)
        why += " [%s]" % parent if parent else ""
    u = float(block.getDefUnits())
    rec = dict(rule=RULE, db=src, mode=mode, layers=layers, layers_not_in_tech=absent, state=state, reason=why, pg_pads=sum(p[4] == "pg" for p in pads),
               tap_pads=sum(p[4] != "pg" for p in pads), missing={k: len(v) for k, v in miss.items()},
               first=[dict(layer=k, kind=p[4], port=p[6], box_um=[v / u for v in p[:4]]) for k, m in miss.items() for p in m[:5]])
    if parent:
        rec["parent"] = parent
    if mode == "add":
        if state == "not judged":
            raise SystemExit("DIE-PADS add refused: " + why)
        dst = env["DPB_ODB_OUT"]
        if os.path.exists(dst):
            raise SystemExit("DIE-PADS add refused: %s exists" % dst)
        for ly, m in miss.items():
            for p in m:
                odb.dbObstruction_create(block, tech.findLayer(ly), *p[:4])
        hits = crossing(_wires(block, layers), pads, int(round(float(env.get("DPB_SPACE_UM", "0.04")) * u)))
        rec.update(added=sum(map(len, miss.values())), db_out=dst, nets_in_pads=len({h[0] for h in hits if h[3] == "overlap"}),
                   nets_to_reroute=len({h[0] for h in hits}), state="blocked", reason="missing blockages added")
        if env.get("DPB_NETS"):
            with open(env["DPB_NETS"], "w") as g:
                g.write("net\tlayer\tpad\tport\tkind\tx0\ty0\tx1\ty1\n")
                for n, ly, p, kind in hits:
                    g.write("\t".join([n, ly, p[4], p[6] or "", kind] + ["%.3f" % (v / u) for v in p[:4]]) + "\n")
        odb.write_db(db, dst + ".part")
        os.replace(dst + ".part", dst)
    with open(env["DPB_JSON"], "w") as g:
        json.dump(rec, g, indent=1)
        g.write("\n")
    print("DIE-PADS %s: %s" % (rec["state"], rec["reason"]))


def kit_setting(kit, name):
    v = re.findall(r"(?m)^\s*(?:override\s+)?export\s+%s\s*[:?]?=\s*(\S+)" % name, open(os.path.join(kit, "config.mk")).read())
    return v[-1] if v else None


DIE_FILES = ("freeze.json", "budget.json", "kit_env_provenance.json")      # written by the kit generator, each names the die of the plan
OTHER_DIES = ("s81_head", "qwen_kvsys", "qwen_compute")      # not S81.  Any other name is checked: the S81 bridges are generated from a plan named "phybr"


def kit_die(kit):
    """-> (die or None, where from).  The die plan the kit was generated from; None when no file names it, one cannot be read, or two disagree.
    The block's name says nothing: columns are col_h9_* / col_h10_*, others svc_hi*, only some s81p_*."""
    seen = {}
    for f in DIE_FILES:
        p = os.path.join(kit, f)
        if not os.path.exists(p):
            continue
        try:
            d = json.load(open(p))
            die = d.get("die") if isinstance(d, dict) else None
        except (OSError, ValueError) as e:
            return None, "%s cannot be read (%s)" % (f, type(e).__name__)
        if isinstance(die, str) and die.strip():
            seen[f] = die.strip()
    if len(set(seen.values())) > 1:
        return None, "the kit's files name different dies: %s" % ", ".join("%s %s" % x for x in sorted(seen.items()))
    if not seen:
        return None, "none of %s names a die" % ", ".join(DIE_FILES)
    return next(iter(seen.values())), ", ".join(sorted(seen))


def gate(kit, db, env=os.environ, runner=None):
    """-> (exit status, line).  Holds detailed route of a block whose pads are not all blocked, and also when the check gave no verdict.
    Left out are only blocks that end below M8 (no wire reaches a pad) and blocks whose kit names another die: the S81 die plan is the
    rule, not the block's name, and a kit that does not say its die is checked like an S81 block."""
    name = kit_setting(kit, "DESIGN_NAME") or "no DESIGN_NAME"
    die, where = kit_die(kit)
    top = kit_setting(kit, "MAX_ROUTING_LAYER") or env.get("MAX_ROUTING_LAYER")
    if die in OTHER_DIES and not name.startswith("s81p_"):
        return OK, "OT_DIE_PADS %s is a block of die %s (%s): not checked" % (name, die, where)
    try:
        if not layers_to(top):
            return OK, "OT_DIE_PADS top signal layer %s: no block wire reaches the pads" % top
        rec = (runner or run_check)(kit, db, top)
        state, why = rec["state"], rec["reason"]
    except Exception as e:
        state, why = "not judged", "the check gave no verdict (%s: %s)" % (type(e).__name__, str(e)[:300])
    if die is None:
        why += " [die of this kit unknown: %s; a block of another die needs its die in one of these files or the override]" % where
    if state == "blocked":
        return OK, "OT_DIE_PADS ok: " + why
    if env.get(ACCEPT_ENV, "").strip():
        return OK, "OT_DIE_PADS %s, accepted by %s=%s: %s" % (state, ACCEPT_ENV, env[ACCEPT_ENV].strip(), why)
    return HOLD, ("OT_DIE_PADS_HOLD %s: %s.  Detailed route refused; add the blockages with die_pads_block.py (DPB_MODE=add) "
                  "and repeat the global route" % (state, why))


def run_check(kit, db, top):
    out = os.path.join(kit, "die_pads_check.json")
    if os.path.exists(out):
        os.unlink(out)
    env = dict(os.environ, DPB_MODE="check", DPB_ODB=db, DPB_JSON=out, DPB_TOP=top)
    env.pop("DPB_PARENT", None)
    if os.path.lexists(os.path.join(kit, PARENT)):
        env["DPB_PARENT"] = os.path.join(kit, PARENT)
    exe = env.get("OPENROAD_EXE", "openroad")
    p = subprocess.run([exe, "-no_init", "-python", "-exit", os.path.abspath(__file__)], env=env, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True)
    if p.returncode or not os.path.exists(out):
        raise RuntimeError("openroad exit %s: %s" % (p.returncode, p.stdout.strip()[-200:]))
    return json.load(open(out))


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "gate":
        rc, line = gate(sys.argv[2], sys.argv[3])
        print(line)
        sys.exit(rc)
    run()
