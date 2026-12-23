"""pinfix: different-net pins of ONE block master (die database abstract) that overlap or lie closer than the layer's spacing rule.
overlap: the shorter pin box is trimmed to GAP off the other (legacy, always).  close (0 < gap < rule, rule from the tech LEF / PINFIX_RULE_NM="M7=40,M8=.."):
reported ALWAYS in nm (kind=close, with master name, pins, distance, boxes, contained flag), trimmed only with PINFIX_TRIM_CLOSE=1 (default off).
Pairs between two different blocks are left alone.  PINFIX_IN / PINFIX_OUT / PINFIX_REPORT"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import odb
import pinfix_core as C

db = odb.dbDatabase.create()
odb.read_db(db, os.environ["PINFIX_IN"])
block = db.getChip().getBlock()
tech = db.getTech()
dbu = block.getDbUnitsPerMicron()


def load_rule():
    """the shared rule function of PIN-GAP (pin_gap_rules.min_gap_nm(layer, axis) -> nm; RuleError on an unknown layer / empty table): no table here.
    PINFIX_RULE_NM="M7:x=32,M7:y=40" is an explicit per-run table (input) that wins; PINFIX_RULE_FN=module:function replaces the function."""
    tab = {}
    for kv in filter(None, os.environ.get("PINFIX_RULE_NM", "").split(",")):
        k, v = kv.split("="); L, ax = k.split(":"); tab[L] = {**tab.get(L, {}), ax: float(v)}
    if tab:
        import pin_gap_rules as R
        return lambda layer, axis: R.min_gap_nm(layer, axis, {l: (v["x"], v["y"]) for l, v in tab.items()})
    import importlib
    mod, fn = os.environ.get("PINFIX_RULE_FN", "pin_gap_rules:min_gap_nm").split(":")
    return getattr(importlib.import_module(mod), fn)


rule = load_rule()
pair_rule = max_rule = pair_gap = None       # default shared rules: width-aware (wide wires 72 nm), the same function view_pin_gap uses
if not os.environ.get("PINFIX_RULE_NM") and not os.environ.get("PINFIX_RULE_FN"):
    import pin_gap_rules as _PR
    pair_rule, max_rule, pair_gap = _PR.pair_min_xy, _PR.max_gap_nm, _PR.pair_gap_nm
masters = {}
for i in block.getInsts():
    m = i.getMaster()
    if str(m.getType()).startswith("BLOCK"):
        masters.setdefault(m.getName(), m)
trim_close = os.environ.get("PINFIX_TRIM_CLOSE") == "1"
report = []
for name, m in sorted(masters.items()):
    boxes = []
    for t in m.getMTerms():
        if str(t.getSigType()) in ("POWER", "GROUND"):
            continue
        for p in t.getMPins():
            for b in p.getGeometry():
                if b.getTechLayer() is not None:
                    boxes.append([b.getTechLayer().getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax(), t.getName(), p, b])
    rep, edits = C.analyse(name, boxes, rule, dbu, trim_close, pair_rule=pair_rule, max_rule=max_rule, pair_gap=pair_gap)
    for b in boxes:
        if id(b) in edits:
            x0, y0, x1, y1 = edits[id(b)]
            layer, pin = b[7].getTechLayer(), b[6]
            odb.dbBox_destroy(b[7])
            odb.dbBox_create(pin, layer, x0, y0, x1, y1)
    report += rep
json.dump(report, open(os.environ["PINFIX_REPORT"], "w"), indent=1)
odb.write_db(db, os.environ["PINFIX_OUT"])
print("PINFIX pairs", len(report), "overlap", sum(r["kind"] == "overlap" for r in report), "overlap_fixed", sum(r["kind"] == "overlap" and r["fixed"] for r in report),
      "close", sum(r["kind"] == "close" for r in report), "close_trimmed", sum(r["kind"] == "close" and r["fixed"] for r in report), "masters", len({r["master"] for r in report}), flush=True)
