# DIE-HEAD-PIPE tapcheck on a chain database (inside openroad -python): env IN=db OUT=json.
# For every die clock tap bterm t_<inst>__<pin> (and every bterm named like <inst>__<mterm>): the instance, the instance terminal of that name,
# is it on the SAME net as the bterm (connected), on another net / no net, and does the bterm shape overlap that terminal's geometry (xy, any layer; same layer flagged).
# Also per master: instance clock/reset/start/landing terminals that sit on NO net.
import collections, json, os, re, sys, odb
db = odb.dbDatabase.create(); odb.read_db(db, os.environ["IN"]); blk = db.getChip().getBlock(); u = blk.getDbUnitsPerMicron()
res = collections.defaultdict(collections.Counter); ex = collections.defaultdict(list)
def geoms(it):
    out = []
    try:
        for L, r in it.getGeometries(): out.append((L.getName(), r.xMin(), r.yMin(), r.xMax(), r.yMax()))   # [[dbTechLayer, Rect]] in the die frame
    except Exception: pass
    return out
for bt in blk.getBTerms():
    m = re.match(r"t_(.+)__([A-Za-z]\w*)$", bt.getName())
    if not m: continue
    inst = blk.findInst(m[1]); c = res[inst.getMaster().getName() if inst else "(no instance)"]
    if inst is None: c["no_instance"] += 1; continue
    it = inst.findITerm(m[2])
    if it is None: c["no_such_terminal"] += 1; ex["no_such_terminal"].append(bt.getName()); continue
    c["taps"] += 1; bn, inn = bt.getNet(), it.getNet()
    c["connected_same_net"] += 1 if (bn is not None and inn is not None and bn.getName() == inn.getName()) else 0
    if inn is None: c["terminal_on_no_net"] += 1
    elif bn is not None and inn.getName() != bn.getName(): c["terminal_on_other_net"] += 1
    gs = geoms(it); ov = same = False
    for bp in bt.getBPins():
        for bx in bp.getBoxes():
            for (L, x0, y0, x1, y1) in gs:
                if x0 < bx.xMax() and x1 > bx.xMin() and y0 < bx.yMax() and y1 > bx.yMin():
                    ov = True; same = same or (bx.getTechLayer() is not None and bx.getTechLayer().getName() == L)
    c["geom_overlap"] += 1 if ov else 0; c["geom_overlap_same_layer"] += 1 if same else 0
    if not ov and len(ex["no_overlap"]) < 5: ex["no_overlap"].append(bt.getName())
unc = collections.defaultdict(collections.Counter); openp = collections.defaultdict(collections.Counter)   # openp: master -> pin name -> instances of it on no net
DOM = [("clock", r"clk(_[tc]\d+)?$"), ("reset", r"(arst_n|rst_o_\d+|rst_start_raw_\d+)$"), ("start", r"start_(i|o_\d+)$"), ("landing", r"(fclk_\w+)$")]
for inst in blk.getInsts():
    mn = inst.getMaster().getName()
    if not inst.getMaster().isBlock(): continue
    for it in inst.getITerms():
        n = it.getMTerm().getName()
        if it.getMTerm().getIoType() != "INPUT": continue          # outputs may stay open; an unconnected INPUT is the defect
        for d, rx in DOM:
            if re.match(rx, n):
                unc[mn][d + "_pins"] += 1
                if it.getNet() is None: unc[mn][d + "_on_no_net"] += 1; openp[mn][n] += 1
out = dict(taps=res, unconnected=unc, open_pins=openp, examples=ex)
json.dump(out, open(os.environ["OUT"], "w"), indent=1, default=lambda o: dict(o))
print("TAPODB", json.dumps({k: dict(v) for k, v in res.items()}, sort_keys=True)[:6000]); print("TAPODB_UNC", json.dumps({k: dict(v) for k, v in unc.items()}, sort_keys=True)[:6000])
sys.stdout.flush(); os._exit(0)
