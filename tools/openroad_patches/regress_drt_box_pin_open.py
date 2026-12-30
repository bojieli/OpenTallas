# open check for the DRT-1231 regression (openroad -python): every PIN of net n must lie in one connected set of metal
# (same-layer overlap; a via joins the layers of its boxes).  Prints "SYN open N": pins not connected to the first one.
import odb

db = odb.dbDatabase.create()
odb.read_db(db, "/tmp/syn.odb")
net = db.getChip().getBlock().findNet("n")
D = odb.dbWireDecoder
groups, prev, layer = [], None, None
dec = D()
dec.begin(net.getWire())
while True:
    op = dec.next()
    if op == D.END_DECODE:
        break
    if op in (D.PATH, D.JUNCTION, D.SHORT, D.VWIRE):
        prev, layer = None, dec.getLayer()
    elif op in (D.POINT, D.POINT_EXT):
        p = dec.getPoint() if op == D.POINT else dec.getPoint_ext()
        layer = dec.getLayer()
        x, y, h = p[0], p[1], layer.getWidth() // 2
        a = prev if prev else (x, y)
        groups.append([(layer.getName(), min(a[0], x) - h, min(a[1], y) - h, max(a[0], x) + h, max(a[1], y) + h)])
        prev = (x, y)
    elif op in (D.VIA, D.TECH_VIA):
        via = dec.getVia() if op == D.VIA else dec.getTechVia()
        groups.append([(b.getTechLayer().getName(), prev[0] + b.xMin(), prev[1] + b.yMin(), prev[0] + b.xMax(), prev[1] + b.yMax())
                       for b in via.getBoxes()])
pins = len(groups)
for bt in net.getBTerms():
    groups.append([(b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax()) for bp in bt.getBPins() for b in bp.getBoxes()])


def touch(a, b):
    return any(p[0] == q[0] and p[1] <= q[3] and q[1] <= p[3] and p[2] <= q[4] and q[2] <= p[4] for p in a for q in b)


seen, todo = {pins}, [pins]
while todo:
    i = todo.pop()
    for j in range(len(groups)):
        if j not in seen and touch(groups[i], groups[j]):
            seen.add(j)
            todo.append(j)
print("SYN open", sum(1 for j in range(pins, len(groups)) if j not in seen))
