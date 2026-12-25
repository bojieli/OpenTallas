# klayout -b -r view_metal_cover_pya.py -rd gds=CORE.gds -rd lefs=A.lef,B.lef -rd out=OUT.json
# real routing metal of a core GDS NOT covered by the view's OBS+PIN shapes (any = the abstract hides real metal from the parent router)
import json, re, pya
LAYERS = {"M1": 19, "M2": 20, "M3": 30, "M4": 40, "M5": 50, "M6": 60, "M7": 70, "M8": 80, "M9": 90}
ly = pya.Layout(); ly.read(gds)
tops = [ly.cell(i) for i in ly.each_top_cell()]
top = max(tops, key=lambda c: c.bbox().area())
dbu = ly.dbu
real = {}
for name, num in LAYERS.items():
    reg = pya.Region()
    for li in ly.layer_indexes():
        if ly.get_info(li).layer == num:
            reg += pya.Region(top.begin_shapes_rec(li))
    reg.merge(); real[name] = reg
res = {"gds": gds, "bbox": str(top.bbox()), "views": {}}
for lef in lefs.split(","):
    cover = {k: pya.Region() for k in LAYERS}
    lay = None
    for ln in open(lef):
        s = ln.strip()
        m = re.match(r"LAYER\s+(\w+)", s)
        if m: lay = m.group(1); continue
        m = re.match(r"RECT\s+(?:MASK\s+\d+\s+)?(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+)", s)
        if m and lay in cover:
            r = [round(float(v) / dbu) for v in m.groups()]
            cover[lay].insert(pya.Box(*r))
    out = {}
    for k in LAYERS:
        cover[k].merge()
        if real[k].is_empty(): continue
        un = (real[k] - cover[k]).merged()
        polys = [p.bbox() for p in un.each()]
        out[k] = dict(real_um2=round(real[k].area() * dbu * dbu, 3), uncovered_um2=round(un.area() * dbu * dbu, 6), n=len(polys),
                      examples=[[round(v * dbu, 4) for v in (b.left, b.bottom, b.right, b.top)] for b in sorted(polys, key=lambda b: -b.area())[:12]])
    res["views"][lef] = out
json.dump(res, open(out_json, "w"), indent=1)
print("COV_DONE")
