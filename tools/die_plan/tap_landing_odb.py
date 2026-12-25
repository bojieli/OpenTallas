# inside openroad -python: env IN=routed db, OUT=json.  For every die clock tap bterm t_<inst>__<pin>: does the metal of ITS NET form a continuous path from the
# port shape through wires and vias onto the pin metal of the instance terminal?  (tap_landing_core.landing; the tap point/overlap test is NOT used.)
# Verdict per tap: LANDED (how: via_on_pin / wire_on_pin) or OPEN (no_path / path_misses_pin); also same_net.  Needs a DETAILED-routed db: on a db without wires every tap is OPEN.
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import odb
from tap_landing_core import landing
db = odb.dbDatabase.create(); odb.read_db(db, os.environ["IN"]); blk = db.getChip().getBlock()
def net_shapes(net):
    out = []
    w = net.getWire()
    if w is not None:
        pi = odb.dbWirePathItr(); pi.begin(w); path = odb.dbWirePath(); ps = odb.dbWirePathShape()
        while pi.getNextPath(path):
            while pi.getNextShape(ps):
                sh = ps.shape
                if sh.isVia():
                    vx, vy = sh.getViaXY(); tv = sh.getTechVia()
                    for b in (tv.getBoxes() if tv is not None else sh.getVia().getBoxes()):       # tech via, or the block via of a routed wire
                        out.append((b.getTechLayer().getName(), vx + b.xMin(), vy + b.yMin(), vx + b.xMax(), vy + b.yMax()))
                else:
                    out.append((sh.getTechLayer().getName(), sh.xMin(), sh.yMin(), sh.xMax(), sh.yMax()))
    for sw in net.getSWires():
        for b in sw.getWires(): out.append((b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()))
    return out
res = collections.defaultdict(collections.Counter); ex = collections.defaultdict(list); rows = []
expect = int(os.environ.get("EXPECT_TAPS", "-1"))      # the plan's tap list count (tap_terminals --count-t-ports ctree.v); -1 = missing = FAIL
for bt in blk.getBTerms():
    if not bt.getName().startswith("t_"): continue
    m = re.match(r"t_(.+)__([A-Za-z]\w*)$", bt.getName())
    inst = blk.findInst(m[1]) if m else None; it = inst.findITerm(m[2]) if inst else None
    if it is None:                                          # a tap with no instance / no such terminal / an unparsable name is OPEN, never skipped
        c = res["(unresolved)"]; c["taps"] += 1; c["open"] += 1; c["no_instance_or_terminal"] += 1; ex["no_instance_or_terminal"].append(bt.getName()); continue
    mn = inst.getMaster().getName(); c = res[mn]; c["taps"] += 1
    net = bt.getNet(); inn = it.getNet(); same = net is not None and inn is not None and net.getName() == inn.getName(); c["same_net"] += 1 if same else 0
    if not same: c["open"] += 1; ex["not_same_net"].append(bt.getName()); continue
    shapes = net_shapes(net); pins = []
    try: pins = [(L.getName(), r.xMin(), r.yMin(), r.xMax(), r.yMax()) for L, r in it.getGeometries()]
    except Exception: pass
    ports = [(b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()) for bp in bt.getBPins() for b in bp.getBoxes()]
    best = (False, "no_pin_or_port")
    for pt in ports:
        for pg in pins:
            r = landing(pt, shapes, pg[1:], pg[0])
            if r[0]: best = r; break
            if best[1] == "no_pin_or_port" or r[1] == "path_misses_pin": best = r
        if best[0]: break
    if best[0]: c["landed"] += 1; c["via_on_pin" if best[1] == "via_on_pin" else "wire_on_pin"] += 1
    else:
        c["open"] += 1; c[best[1]] += 1
        if len(ex[best[1]]) < 10: ex[best[1]].append(bt.getName())
json.dump(dict(taps=res, examples=ex), open(os.environ["OUT"], "w"), indent=1)
tot = collections.Counter()
for v in res.values(): tot.update(v)
print("TAP_LANDING taps", tot["taps"], "same_net", tot["same_net"], "landed", tot["landed"], "open", tot["open"], dict((k, tot[k]) for k in ("no_path", "path_misses_pin", "no_pin_or_port")))
print("TAP_LANDING_PASS" if expect > 0 and tot["landed"] == expect == tot["taps"] else "TAP_LANDING_FAIL", "expected", expect); sys.stdout.flush(); os._exit(0)
