"""Inspect the physical M5 coverage of two t13 parent patch sites in a routed ODB.

Run OpenROAD -python -exit inside the image with T13_M5_DB and T13_M5_JSON.
A missing patch after natural reroute requires rechecking the two sites against
the signed decoder rather than assuming prior patch evidence still applies.
"""
import json
import os
from pathlib import Path
import odb

original = os.environ["T13_M5_DB"]
db = odb.dbDatabase.create()
odb.read_db(db, original)
block = db.getChip().getBlock()
assert block.getDbUnitsPerMicron() == 1000 and block.getName() == "s81p_serdes__t13"
rows = []
for bit, number, x, y0, y1 in [(16,61846,1335864,820846,820898),(21,61648,1356264,808981,809033)]:
    net = block.findNet(f"u_bound.u_core.u_dec.u_lpl_6_r.g_ck\\[{bit}\\].u_local/net{number}")
    if net is None:
        net = block.findNet(f"u_bound.u_core.u_dec.u_lpl_6_r.g_ck[{bit}].u_local/net{number}")
    assert net is not None and net.getITermCount() == 2 and net.getWire()
    rect = (x-12, y0, x+12, y1)
    pieces = []
    def take(layer, a, b, c, d):
        if layer.getName() != "M5":
            return
        a, b, c, d = max(a, rect[0]), max(b, y0), min(c, rect[2]), min(d, y1)
        if a < c and b < d:
            pieces.append((a,b,c,d))
    it, path, ps = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    wire = net.getWire()
    it.begin(wire)
    while it.getNextPath(path):
        while it.getNextShape(ps):
            s = ps.shape
            if s.isVia():
                via = s.getTechVia() or s.getVia()
                vx, vy = s.getViaXY()
                for r in via.getBoxes():
                    take(r.getTechLayer(), vx+r.xMin(), vy+r.yMin(), vx+r.xMax(), vy+r.yMax())
            else:
                take(s.getTechLayer(), s.xMin(), s.yMin(), s.xMax(), s.yMax())
    decoder = odb.dbWireDecoder()
    decoder.begin(wire)
    point = None
    while True:
        op = decoder.next()
        if op == decoder.END_DECODE: break
        if op == decoder.POINT: point = decoder.getPoint()
        if op == decoder.POINT_EXT: point = decoder.getPoint_ext()[:2]
        if op == decoder.RECT and point is not None:
            j = decoder.getJunctionId()
            a,b,c,d = (wire.getData(j+i) for i in range(4))
            take(decoder.getLayer(),point[0]+min(a,c),point[1]+min(b,d),point[0]+max(a,c),point[1]+max(b,d))
    missing = sum(not any(a <= u < c and b <= v < d for a,b,c,d in pieces)
                  for u in range(rect[0],rect[2]) for v in range(y0,y1))
    rows.append(dict(bit=bit,net=net.getName(),pins=net.getITermCount(),rect_nm=rect,
                     missing_nm2=missing,complete=missing==0))
Path(os.environ["T13_M5_JSON"]).write_text(json.dumps(rows,indent=2)+"\n")
print("T13_M5_READBACK", rows)
if any(not r["complete"] for r in rows):
    raise ValueError("Incomplete target M5 coverage; if route changed, re-evaluate the merged sites")

