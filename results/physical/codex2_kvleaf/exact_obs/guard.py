import hashlib
import json
import re
import os
import sys
from pathlib import Path
import xml.etree.ElementTree as ET
sys.path.insert(0, "/work/tools")
import corridor_view as cv

def run(n):
    path = Path(n)
    base = cv.Lef(path / "base.lef")
    gds = path / "source.gds"
    core = cv.Core(gds, base.master)
    meta = json.loads((path / "original.gds.json").read_text())
    assert core.empty_cells() == []
    meta["empty_cells"] = []
    local_meta = path / "source.gds.json"
    local_meta.write_text(json.dumps(meta, indent=2))
    layer_map = {}
    lyt = Path("/OpenROAD-flow-scripts/flow/platforms/asap7/FreePDK_ASAP7_Tech/Back_End/klayout")
    platform = Path("/OpenROAD-flow-scripts/flow/platforms/asap7")
    for fn in platform.rglob("*.lyp"):
        for prop in ET.parse(fn).getroot().iter("properties"):
            name = (prop.findtext("name") or "").strip().split()
            source = (prop.findtext("source") or "").split("/")[0]
            if name and source.isdigit():
                for token in re.findall(r"(?<![a-z0-9])(M|VIA|V)([1-9])(?![a-z0-9])", " ".join(name).upper(), re.I):
                    layer_map.setdefault(("V" if token[0].upper().startswith("V") else "M")+token[1], int(source))
                if int(source) in (35,40,45): print(name,source,flush=True)
    print(layer_map, flush=True)
    macro = core.region([(0, 0, base.w, base.h)])
    new, layers, stats = {}, {}, {}
    for i in (4, 5, 6):
        name = f"M{i}"
        base_obs = core.region(base.obs_rects(name))
        if base_obs.area() < .8 * macro.area():
            continue
        num = layer_map[name]
        assert num == i*10
        metal = core.metal(num)
        if metal.area() >= .4 * macro.area():
            continue
        cuts = [layer_map[f"V{j}"] for j in (i-1, i)]
        g = 48 if i < 6 else 64
        guard = metal.sized(g * core.nm)
        for cut in cuts:
            guard += core.metal(cut).sized(g * core.nm)
        pins = core.region([r for rs in base.pin_rects(name).values() for r in rs])
        new[name] = cv.nm_rects(core, (guard & macro) - pins)
        layers[name] = num
        stats[name] = dict(base_pct=100*base_obs.area()/macro.area(), real_gds_pct=100*metal.area()/macro.area(), cut_layers=cuts, guard_nm=g)
    assert new
    out = path / "guarded.lef"
    out.write_text(base.with_obs(new))
    rec = cv.run_check(path / "base.lef", out, gds, local_meta, layers, [(0,0,base.w,base.h)], 48,24,"", path / "source.odb")
    assert rec["verdict"] == "PASS", rec
    for name, num in layers.items():
        new_obs = core.region(cv.Lef(out).obs_rects(name))
        pins = core.region([r for rs in base.pin_rects(name).values() for r in rs])
        raw = core.metal(num)
        for cut in stats[name]["cut_layers"]:
            raw += core.metal(cut)
        exposure = ((raw.sized(stats[name]["guard_nm"]*core.nm) & macro) - new_obs) - pins
        assert exposure.is_empty()
        stats[name].update(cut_and_metal_guard_exposure_um2=0, new_pct=100*new_obs.area()/macro.area())
    rec["guarded_layer_stats"] = stats
    rec["written_by"] = cv.sha256_file(__file__)
    rec["exact_nonobs_bytes_equal"] = base.head == cv.Lef(out).head and base.tail == cv.Lef(out).tail
    (path/"guarded.json").write_text(json.dumps(rec,indent=2,default=str))
    cv.file_pack(Path("guard/pack"),out,gds,local_meta,rec)
    print(n,stats, flush=True)
for n in ("e5","e6"):
    run(n)
