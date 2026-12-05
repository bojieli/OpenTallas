import json
import re
from pathlib import Path
import pya
out = {}
for path in sorted({p.stem:p for folder in ('/in','/bound') for p in Path(folder).glob('*.gds')}.values()):
    master = path.stem
    lef = Path('/views', master + '.lef').read_text()
    ly = pya.Layout()
    ly.read(str(path))
    top = ly.cell(master)
    if not top:
        out[master] = {'error':'top absent','tops':[x.name for x in ly.top_cells()]}
        continue
    pins = {}
    labels = {}
    def layernum(name):
        return 19 if name == 'M1' else int(name[1:])*10
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        if info.datatype == 251:
            pins[info.layer] = pya.Region(top.shapes(li))
        if info.datatype == 2:
            for shape in top.shapes(li).each():
                if shape.is_text():
                    t = shape.text
                    labels.setdefault((info.layer,t.string), []).append(t.trans.disp)
    size = re.search(r'SIZE\s+([\d.]+) BY ([\d.]+)', lef)
    expected = [float(x) for x in size.groups()]
    rec = out[master] = dict(size=expected, outline=str(top.dbbox()), nrect=0, touching=0,
                             label_same=0, sample=[],labels=len(labels))
    for pin, body in re.findall(r'(?ms)^  PIN (\S+).*?\n(.*?)^  END \1\s*$', lef):
        layer = None
        rec.setdefault('pins',0)
        rec['pins'] += 1
        pin_labels = 0
        pin_hits = 0
        for line in body.splitlines():
            fields=line.split()
            if fields[:1] == ['LAYER']:
                layer = layernum(fields[1])
            if fields[:1] != ['RECT']:
                continue
            rect = pya.Box(*[round(float(v)/ly.dbu) for v in fields[1:5]])
            found = not (pya.Region(rect) & pins.get(layer,pya.Region())).is_empty()
            named = any(rect.contains(pya.Point(q.x,q.y)) for q in labels.get((layer,pin),[]))
            pin_labels += named
            pin_hits += found
            rec['nrect'] += 1
            rec['touching'] += found
            rec['label_same'] += named
            if not found and len(rec['sample']) < 3:
                rec['sample'].append([pin,layer,str(rect)])
        if not pin_hits:
            rec.setdefault('pins_without_any_overlap',[]).append(pin)
        if not pin_labels:
            rec.setdefault('pins_without_own_label',[]).append(pin)
    print(master, rec, flush=True)
Path('/out/pin_identity.json').write_text(json.dumps(out,indent=1))
