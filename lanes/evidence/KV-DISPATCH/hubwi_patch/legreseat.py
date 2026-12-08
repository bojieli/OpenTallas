# legreseat.py -- openroad -python (env IN, OUT[, REACH_UM]): spread movable (not FIRM) flops evenly along long legs of a
# global-placed database, before resize/legalisation.  Same leg definition as PD-LINT pd_legs.py (through buffers/inverters only).
import odb, json, os, re
db = odb.dbDatabase.create(); odb.read_db(db, os.environ["IN"])
blk = db.getChip().getBlock(); U = float(db.getTech().getDbUnitsPerMicron())
REACH = float(os.environ.get("REACH_UM", "405"))
bufre = re.compile(r"^(HB|BUF|INV|CKINV|CKBUF)", re.I); seq = re.compile(r"DFF|SDF|DHL|DLL|LATCH", re.I)
kind = {}
def kd(i):
    m = i.getMaster(); n = m.getName(); k = kind.get(n)
    if k is None:
        k = kind[n] = (1 if m.isBlock() else 2 if bufre.search(n) else 3 if seq.search(n) else 0)
    return k
def movable(i):
    return kd(i) == 3 and i.getPlacementStatus() not in ("FIRM", "LOCKED", "COVER")
def center(i):
    r = i.getBBox(); return ((r.xMin() + r.xMax()) / (2 * U), (r.yMin() + r.yMax()) / (2 * U))
def bpos(bt):
    ok, x, y = bt.getFirstPinLocation(); return (x / U, y / U) if ok else None
pos = {}        # movable flop name -> current centre
def ref(it):
    """a leg end: ('m', name) for a movable flop, else a fixed point"""
    i = it.getInst()
    if movable(i):
        n = i.getName(); pos.setdefault(n, center(i)); return ("m", n)
    if kd(i) == 1:
        r = it.getBBox(); return ("f", ((r.xMin() + r.xMax()) / (2 * U), (r.yMin() + r.yMax()) / (2 * U)))
    return ("f", center(i))
def up(net):
    for _ in range(200):
        if net is None: return None
        d = next((it for it in net.getITerms() if it.isOutputSignal()), None)
        if d is None:
            for bt in net.getBTerms():
                if bt.getIoType() == "INPUT" and bpos(bt): return ("f", bpos(bt))
            return None
        i = d.getInst()
        if kd(i) != 2: return ref(d)
        net = next((o.getNet() for o in i.getITerms() if o.isInputSignal()), None)
def down(i):
    out = []; stack = [o.getNet() for o in i.getITerms() if o.isOutputSignal() and o.getNet() is not None]; k = 0
    while stack and len(out) < 64 and k < 300:
        net = stack.pop(); k += 1
        for it in net.getITerms():
            if it.isOutputSignal(): continue
            j = it.getInst()
            if kd(j) == 2: stack += [o.getNet() for o in j.getITerms() if o.isOutputSignal() and o.getNet() is not None]
            elif it.getSigType() != "CLOCK": out.append(ref(it))
        for bt in net.getBTerms():
            if bt.getIoType() != "INPUT" and bpos(bt): out.append(("f", bpos(bt)))
    return out
inst = {}; U_, D_ = {}, {}
for i in blk.getInsts():
    if not (movable(i) and i.isPlaced()): continue
    n = i.getName(); inst[n] = i; pos.setdefault(n, center(i))
    d = next((it.getNet() for it in i.getITerms() if it.getMTerm().getName() in ("D", "SI")), None)
    U_[n] = up(d); D_[n] = down(i)
at = lambda r: pos[r[1]] if r[0] == "m" else r[1]
man = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])
def ends(n):
    P = at(U_[n]) if U_[n] else None
    q = [at(r) for r in D_[n]]
    Q = (sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)) if q else None
    return P, Q, q
def worst(c, P, q):
    return max([man(P, c)] + [man(c, x) for x in q])
def census():
    legs = long = 0; mx = 0.0
    for n in inst:
        if U_[n]:
            d = man(at(U_[n]), pos[n]); legs += 1; long += d > REACH; mx = max(mx, d)
    return dict(movable_flop_input_legs=legs, long=long, max_um=round(mx))
before = census(); start = dict(pos)
for it in range(60):
    moved = 0
    for n in inst:
        P, Q, q = ends(n)
        if P is None or Q is None: continue
        c = pos[n]; w = worst(c, P, q)
        if w <= 0.75 * REACH: continue
        t = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
        if worst(t, P, q) < w - 1.0:
            pos[n] = t; moved += 1
    if not moved: break
n_moved = 0
core = blk.getCoreArea()
for n, i in inst.items():
    if man(pos[n], start[n]) < 2.0: continue
    r = i.getBBox(); w, h = r.xMax() - r.xMin(), r.yMax() - r.yMin()
    x = int(pos[n][0] * U - w / 2); y = int(pos[n][1] * U - h / 2)
    x = min(max(x, core.xMin()), core.xMax() - w); y = min(max(y, core.yMin()), core.yMax() - h)
    i.setLocation(x, y); n_moved += 1
print("LEGRESEAT before", json.dumps(before), "after", json.dumps(census()), "moved", n_moved, "of", len(inst), "movable flops; rounds", it + 1)
odb.write_db(db, os.environ["OUT"])
