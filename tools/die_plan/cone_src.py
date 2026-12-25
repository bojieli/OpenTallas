# openroad -python cone_src.py ODB OUT.json : for every station-0 ist flop (u_ist_<bus>_0/q[b]) the location of the flop
# and the centroid / extent of its driver cone's sequential startpoints (flops, macro pins, ports), traced backward
# through combinational cells.  QC-R3-SUL1ST P-PLAN-RELAY-SOURCE-MISATTRIB 11-29.
import sys, json, re
import odb
from openroad import Design, Tech
odbf, out = sys.argv[1], sys.argv[2]
db = odb.dbDatabase.create()
odb.read_db(db, odbf)
blk = db.getChip().getBlock()
dbu = blk.getDbUnitsPerMicron()
NODE_CAP = 200000
rx = re.compile(r"u_ist_(.+?)_0\\?/q\\?\[(\d+)\\?\]")

def is_seq(inst):
    m = inst.getMaster()
    return m.isBlock() or "DFF" in m.getName() or "DHL" in m.getName() or "DLL" in m.getName() or "SDF" in m.getName()

def ctr(inst):
    b = inst.getBBox()
    return ((b.xMin() + b.xMax()) / 2 / dbu, (b.yMin() + b.yMax()) / 2 / dbu)

def sources(inst, d_iterm):
    pts, seen, stack, n = [], set(), [d_iterm], 0
    while stack and n < NODE_CAP:
        it = stack.pop(); n += 1
        net = it.getNet()
        if net is None:
            continue
        for bt in net.getBTerms():
            if bt.getIoType() == "INPUT":
                bb = bt.getBBox(); pts.append(("port:" + bt.getName(), (bb.xMin() + bb.xMax()) / 2 / dbu, (bb.yMin() + bb.yMax()) / 2 / dbu))
        for dr in net.getITerms():
            if not dr.isOutputSignal():
                continue
            di = dr.getInst()
            if di.getId() in seen:
                continue
            seen.add(di.getId())
            if is_seq(di):
                x, y = ctr(di); pts.append((di.getName(), x, y))
            else:
                for i2 in di.getITerms():
                    if i2.isInputSignal():
                        stack.append(i2)
    return pts, bool(stack)          # truncated: the node cap stopped the walk with work left (consumers fail closed)

res = []
sample = [i.getName() for i in blk.getInsts() if "u_ist_x_ctl_o_0" in i.getName()][:3]
print("SAMPLE", sample)
for inst in blk.getInsts():
    m = rx.search(inst.getName())
    if not m or "DFF" not in inst.getMaster().getName():
        continue
    d = next((t for t in inst.getITerms() if t.getMTerm().getName() == "D"), None)
    if d is None:
        continue
    pts, trunc = sources(inst, d)
    fx, fy = ctr(inst)
    if pts:
        cx = sum(p[1] for p in pts) / len(pts); cy = sum(p[2] for p in pts) / len(pts)
        far = max(pts, key=lambda p: abs(p[1] - fx) + abs(p[2] - fy))
    else:
        cx = cy = None; far = None
    res.append(dict(inst=inst.getName(), bus=m.group(1), bit=int(m.group(2)), flop=[round(fx, 2), round(fy, 2)],
                    nsrc=len(pts), centroid=None if cx is None else [round(cx, 2), round(cy, 2)],
                    far=None if far is None else [far[0], round(far[1], 2), round(far[2], 2)],
                    truncated=trunc, srcs=[[p[0], round(p[1], 1), round(p[2], 1)] for p in pts]))
json.dump(res, open(out, "w"), indent=0)
print("CONE-SRC", len(res), "station-0 flops ->", out)
