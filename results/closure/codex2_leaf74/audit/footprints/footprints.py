"""Supplement native merged markers with the locations of empty SRAM macros in the routed DEF."""
import argparse
from collections import Counter
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re

# Transform points in the unrotated local [0,w] x [0,h] die rectangle about
# its translated, oriented lower-left corner in the DEF row.
def transform(x, y, w, h, orient):
    return {
        "N": (x, y), "S": (w - x, h - y), "W": (h - y, x), "E": (y, w - x),
        "FN": (w - x, y), "FS": (x, h - y), "FE": (h - y, w - x), "FW": (y, x),
    }[orient]

def moved_box(bounds, w, h, dx, dy, orient):
    points = [transform(x, y, w, h, orient) for x in (bounds[0], bounds[2]) for y in (bounds[1], bounds[3])]
    xs, ys = zip(*points)
    return [dx + min(xs), dy + min(ys), dx + max(xs), dy + max(ys)]

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(4 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def lef_size(path):
    master = None
    origin = (Decimal(0), Decimal(0))
    size = None
    with path.open() as f:
        for line in f:
            bits = line.strip().split()
            if not bits:
                continue
            if bits[0] == "MACRO" and len(bits) == 2:
                master = bits[1]
            elif master:
                if bits[0] == "ORIGIN":
                    origin = tuple(map(Decimal,bits[1:3]))
                if bits[0] == "SIZE":
                    size = (Decimal(bits[1]), Decimal(bits[3]))
                if bits[0] in ("PIN", "OBS", "END"):
                    break
    if not master or size is None or origin != (0,0):
        raise ValueError(f"LEF must define a sized, zero-origin master: {path}")
    return master, size

def placements(path, selected):
    vals = {}
    orientation = re.compile(r"\+\s+(?:FIXED|PLACED|COVER)\s+\(\s*(-?\d+)\s+(-?\d+)\s*\)\s+(\w+)")
    units = None
    component_section = False
    current = []
    with path.open() as f:
        for line in f:
            line = line.strip()
            if not component_section:
                if line.startswith("UNITS DISTANCE MICRONS "):
                    units = int(line.split()[3])
                elif line.startswith("COMPONENTS "):
                    component_section = True
                continue
            if line == "END COMPONENTS":
                if current:
                    raise ValueError("unterminated DEF component")
                break
            if not current:
                words = line.split(None,3)
                if len(words) < 3 or words[0] != "-" or words[2] not in selected:
                    continue
            current.append(line)
            if line.endswith(";"):
                record = " ".join(current)
                _, name, master, _ = record.split(None,3)
                m = orientation.search(record)
                if not m or name in vals:
                    raise ValueError(f"no unique placement for {name}")
                vals[name] = dict(master=master, xy=[int(m[1]),int(m[2])], orient=m[3])
                current = []
        else:
            raise ValueError("DEF missing END COMPONENTS")
    if not units:
        raise ValueError("DEF units missing")
    return units, vals

def overlaps(a,b):
    return min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1])

def classify(marker, rows):
    hits = [r for r in rows if overlaps(marker["bbox"],r["bbox_um"])]
    return dict(native_zone=marker["zone"], native_master=marker.get("master"), category=marker["category"],
                count=marker.get("count",1), bbox=marker["bbox"], bbox_dbu=marker.get("bbox_dbu"),
                window=marker.get("window"), memory_paths=[r["path"] for r in hits],
                memory_masters=sorted({r["master"] for r in hits}),
                # The independent SRAM overlay does not demote a native hard-core violation.
                supplemental_zone="HARDCORE" if marker["zone"] == "HARDCORE" else ("UNCHECKED" if hits else marker["zone"]))

def run(kit, routed_def, cells_file, nested_file, out, markers=None, odb_ref=None):
    loaded = json.loads(cells_file.read_text())
    expected = {r["physical_inst"]:r["physical_master"] for r in json.loads((kit / "bound_macro_paths.json").read_text())["rows"]}
    selected = set(expected.values())
    lefs, size_um = {}, {}
    for p in sorted((kit / "macros").glob("*.lef")):
        master, size = lef_size(p)
        if master in selected:
            if master in size_um:
                raise ValueError(f"ambiguous LEF for {master}")
            lefs[master], size_um[master] = p,size
    if set(lefs) != selected:
        raise ValueError(f"missing master dimensions: {selected - set(lefs)}")
    units, placed = placements(routed_def,selected)
    if {n:r["master"] for n,r in placed.items()} != expected:
        raise ValueError("routed DEF physical instances differ from bound_macro_paths")
    nested = json.loads(nested_file.read_text())
    rows, shapes = [], {}
    def add(path, master, orient, bbox, level):
        rows.append(dict(path=path,master=master,orient=orient,bbox_dbu=bbox,
                         bbox_um=[x/units for x in bbox],level=level))
    for n,r in sorted(placed.items()):
        m, orient, (dx,dy) = r["master"], r["orient"], r["xy"]
        dims = [v*units for v in size_um[m]]
        if any(v != int(v) for v in dims):
            raise ValueError(f"{m} outline off DEF grid")
        w,h = map(int,dims)
        bbox = moved_box([0,0,w,h],w,h,dx,dy,orient)
        shapes[n] = bbox
        if m.startswith("ot_sram_"):
            add(n,m,orient,bbox,"top")
        if m not in nested:
            continue
        c = nested[m]
        bx,by,ex,ey = c["die_dbu"]
        src = c["dbu_um"]
        if (ex-bx)*units != w*src or (ey-by)*units != h*src:
            raise ValueError(f"{m} parent LEF size and signed ODB die mismatch")
        for mem in c["memories"]:
            base = [bx,by,bx,by]
            scaled = [(a-b)*units for a,b in zip(mem["bbox_dbu"],base)]
            if any(v % src for v in scaled):
                raise ValueError(f"{m} nested box off parent DBU")
            box = moved_box([v//src for v in scaled],w,h,dx,dy,orient)
            add(f"{n}/{mem['inst']}",mem["master"],f"{orient}/{mem['orient']}",box,"nested")
    if odb_ref:
        check = json.loads(odb_ref.read_text())
        if check["dbu_um"] != units or check["boxes"] != shapes:
            raise ValueError(f"independent final ODB bounds do not match DEF/LEFs for {sorted(n for n in set(shapes)|set(check['boxes']) if shapes.get(n)!=check['boxes'].get(n))}")
    invalid = [r for r in loaded["empty_allowed"] if r["bbox"][2] <= r["bbox"][0] or r["bbox"][3] <= r["bbox"][1]]
    native_sram = Counter(r["master"] for r in loaded["empty_allowed"] if r["master"].startswith("ot_sram_"))
    top_sram = Counter(r["master"] for r in rows if r["level"]=="top")
    if native_sram != top_sram:
        raise ValueError("native top SRAM inventory disagrees with named DEF")
    provenance = dict(routed_def_sha256=digest(routed_def),native_cells_sha256=digest(cells_file),
                      nested_receipt_sha256=digest(nested_file),bound_lefs_sha256={m:digest(p) for m,p in lefs.items()})
    result = dict(dbu_um=units, parent_instances=len(placed), independent_odb_boxes=len(shapes) if odb_ref else None,
                  by_master=dict(Counter(r["master"] for r in rows)), footprints=rows, invalid_native_bboxes=invalid,
                  native_unnamed_empty_instances=sum(not r["inst"] for r in loaded["empty_allowed"]),
                  source=provenance, marker_data="ABSENT", examined_markers=None)
    if markers is not None:
        cat, zone, migrations = Counter(), Counter(), Counter()
        examined = found = 0
        with markers.open() as f, (out/"markers.jsonl").open("w") as writer:
            for line in f:
                indexed = classify(json.loads(line),rows)
                count=indexed["count"]
                examined += count
                if indexed["memory_paths"]:
                    found+=count
                    cat[indexed["category"]]+=count
                    zone[indexed["native_zone"]]+=count
                migrations[f"{indexed['native_zone']}->{indexed['supplemental_zone']}"]+=count
                writer.write(json.dumps(indexed,separators=(",",":"))+"\n")
        result.update(marker_data="COMPLETE",examined_markers=examined,markers_overlapping_sram=found,
                      overlapping_by_category=dict(cat),overlapping_by_native_zone=dict(zone),zone_transitions=dict(migrations))
        provenance["native_markers_sha256"]=digest(markers)
    (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    return result

if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    for k in ("kit","def","cells","nested","out"):
        ap.add_argument("--"+k, required=True, type=Path)
    ap.add_argument("--markers",type=Path)
    ap.add_argument("--odb-reference",type=Path)
    a=vars(ap.parse_args())
    a["out"].mkdir(exist_ok=True,parents=True)
    r=run(a["kit"],a["def"],a["cells"],a["nested"],a["out"],a["markers"],a["odb_reference"])
    print("DEF SRAM footprints",r["by_master"],"native invalid",len(r["invalid_native_bboxes"]),"marker data",r["marker_data"])
