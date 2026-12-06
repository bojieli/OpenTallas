import hashlib
import json
import sys
from pathlib import Path
sys.path.insert(0, "/work/tools")
import corridor_view as cv
for name in ("e5","e6"):
    d = Path(name)
    base = cv.Lef(d/"base.lef")
    rec = json.loads((d/"receipt.json").read_text())
    new = cv.Lef(d/f"{base.master}.lef")
    assert cv.sha256_file(new.path) == rec["out_sha256"]
    guarded = cv.Lef(d/"guarded.lef")
    core = cv.Core(d/"source.gds", base.master)
    layers = rec["layers"]
    macro = core.region([(0,0,base.w,base.h)])
    stats = {}
    for layer in layers:
        i = int(layer[1:])
        changed = core.region(new.obs_rects(layer))
        ref = core.region(guarded.obs_rects(layer))
        origpins = core.region([r for rs in base.pin_rects(layer).values() for r in rs])
        pins = core.region([r for rs in new.pin_rects(layer).values() for r in rs])
        guard_nm = 48 if i < 6 else 64
        real = core.metal(i*10)
        cuts = core.metal(i*10-5) + core.metal(i*10+5)
        raw_exposed = (real & macro) - (changed + pins)
        metal_exposed = (real.sized(guard_nm*core.nm) & macro) - (changed + pins)
        exposed = ((real+cuts).sized(guard_nm*core.nm) & macro) - (changed + pins)
        stats[layer] = dict(guard_nm=guard_nm, raw_metal_exposed_um2=core.um2(raw_exposed),
            guard_metal_exposed_um2=core.um2(metal_exposed), guard_metal_and_cuts_exposed_um2=core.um2(exposed),
            official_extra_open_vs_guarded_um2=core.um2(ref-changed), official_extra_blocked_vs_guarded_um2=core.um2(changed-ref),
            added_pin_um2=core.um2(pins-origpins), removed_pin_um2=core.um2(origpins-pins))
    out = dict(verdict=rec["verdict"], source_form_layers=layers, sha256=rec["out_sha256"], size_equal=(base.w,base.h)==(new.w,new.h),
        exact_pin_bytes=base.head==new.head, exact_unselected_bytes=base.text_without(set(layers))==new.text_without(set(layers)),
        result=stats)
    (d/"official_gds_audit.json").write_text(json.dumps(out,indent=2))
    print(name,out,flush=True)
    union_rects = {}
    unionstats = {}
    for layer in layers:
        changed = core.region(new.obs_rects(layer))
        protected = core.region(guarded.obs_rects(layer))
        pins = core.region([r for rs in new.pin_rects(layer).values() for r in rs])
        origpins = core.region([r for rs in base.pin_rects(layer).values() for r in rs])
        combined = (changed + protected + (pins - origpins)).merged()
        union_rects[layer] = cv.nm_rects(core,combined)
        unionstats[layer] = {"blocked_pct":100 * combined.area()/macro.area(),"rects":len(union_rects[layer])}
    union_out = d/"pinned_guarded.lef"
    union_out.write_text(base.with_obs(union_rects))
    union_read = cv.Lef(union_out)
    assert union_read.head==base.head and union_read.tail==base.tail
    assert union_read.text_without(set(layers)) == base.text_without(set(layers))
    for layer in layers:
        actual = core.region(union_read.obs_rects(layer))
        protected = core.region(guarded.obs_rects(layer))
        changed = core.region(new.obs_rects(layer))
        assert (protected - actual).is_empty() and (changed - actual).is_empty()
    unionrec=cv.run_check(d/"base.lef",union_out,d/"source.gds",d/"source.gds.json",{k:int(k[1:])*10 for k in layers},[(0,0,base.w,base.h)],48,24,"",d/"source.odb")
    assert unionrec["verdict"]=="PASS",unionrec
    unionrec.update(union_stats=unionstats,exact_base_pins=True,includes_all_pinned_form_obs=True,
        includes_all_verified_cut_guard_obstructions=True,source_form_sha256=rec["out_sha256"],
        source_form_receipt_sha256=cv.sha256_file(d/"receipt.json"),guarded_lef_sha256=cv.sha256_file(guarded.path))
    (d/"pinned_guarded.json").write_text(json.dumps(unionrec,indent=2,default=str))
    cv.file_pack(Path("audit/pack"),union_out,d/"source.gds",d/"source.gds.json",unionrec)
    print("pinned_guarded",name,unionstats,flush=True)
