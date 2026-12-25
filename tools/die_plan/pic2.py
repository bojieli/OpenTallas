"""pic2.py (S81-DSDV-XSTREET, COORD 12-18): FILE-DERIVED die-level evidence for a block's PG die obligations.  NOT a stitched die build.
Block metal on M8..M12 is read from the block's DEF (NETS + SPECIALNETS routing, vias from the tech LEF / DEF VIAS, widened by the
layer default width) plus the block macros' LEF obstructions / pins on those layers.  For every obligation box of the block record,
placed at the plan's die instance(s) of the type, tools/die_plan/die_pg_stack14.contacts() (the die PG tool's own geometry) decides:
strict mode (metal blocks the pad) -> TIED when >= 1 contact; slide mode reported too.  Writes opentallas.pg_die_obligation.v1.
  python3 -I pic2.py DEF TECH_LEF MACRO_LEF_DIR RECORD PLAN TYPE STACK_DIR OUT
"""
import hashlib, json, os, re, sys
DEF, TLEF, MDIR, RECORD, PLAN, TN, STACK, OUT = sys.argv[1:9]
sys.path.insert(0, STACK)
import die_pg_stack14 as S

PAD_LAYERS = ("M8", "M9", "M10", "M11", "M12")

def lef_layers_vias(path):
    width, vias, layer_names = {}, {}, set()
    cur = None; vname = None; vlayer = None
    for ln in open(path, errors="replace"):
        s = ln.split()
        if not s: continue
        if s[0] == "LAYER" and vname is None and len(s) >= 2 and cur is None:
            cur = s[1]; layer_names.add(cur); continue
        if cur and s[0] == "WIDTH" and cur not in width:
            width[cur] = float(s[1])
        if cur and s[0] == "END" and len(s) > 1 and s[1] == cur:
            cur = None; continue
        if s[0] == "VIA" and len(s) >= 2:
            vname = s[1]; vias[vname] = {}; continue
        if vname:
            if s[0] == "LAYER": vlayer = s[1]; continue
            if s[0] == "RECT" and vlayer:
                vias[vname].setdefault(vlayer, []).append(tuple(float(v) for v in s[1:5]))
            if s[0] == "END" and len(s) > 1 and s[1] == vname:
                vname = None; vlayer = None
    return width, vias

width_um, vias_um = lef_layers_vias(TLEF)
rec = json.load(open(RECORD))
pg = rec["checks"]["pg_connectivity"]
obl = pg["die_obligations"]
plan_raw = open(PLAN, "rb").read()
plan = json.loads(plan_raw)
plan_sha = hashlib.sha256(plan_raw).hexdigest()
w_um, h_um = plan["partition_types"][TN]["outline_um"]
W, H = int(round(w_um * 1000)), int(round(h_um * 1000))
insts = [p for p in plan["partitions"] if p.get("type") == TN]
dw, dh = [int(round(v * 1000)) for v in plan["die"]["outline_um"]]
rows = S.m14_rows(dh)
stripes = S.m13_stripes(dw)
try:
    domains = S.snap_domains(S.plan_domains(plan), dw, dh)
except Exception:
    domains = []
cols = []
for o in obl:
    for b in o["boxes"]:
        x0, _, x1, _ = [int(round(v * 1000)) for v in b["bbox_um"]]
        xc = (x0 + x1) // 2
        cols.append((xc - S.PAD_W // 2 - S.SP, xc + S.PAD_W // 2 + S.SP))
cx0 = min(a for a, _ in cols); cx1 = max(b for _, b in cols)
metal = []
def keep(layer, x0, y0, x1, y1):
    if layer not in PAD_LAYERS or x1 < cx0 or x0 > cx1: return
    if any(x0 < b and x1 > a for a, b in cols):
        metal.append((layer, x0, y0, x1, y1))

# ---- DEF ----
dbu = 1000; defvias = {}
sect = None; buf = []
stats = dict(seg=0, via=0, srect=0)
def via_boxes(name):
    if name in defvias: return defvias[name]
    v = vias_um.get(name)
    if v: return {L: [tuple(int(round(c * dbu)) for c in r) for r in rs] for L, rs in v.items()}
    return None
def handle_route(tokens, special):
    layer = None; prev = None; i = 0; w = None
    while i < len(tokens):
        t = tokens[i]
        if t in ("ROUTED", "NEW", "FIXED", "COVER", "SHIELD") and i + 1 < len(tokens):
            if t == "SHIELD": i += 1
            layer = tokens[i + 1]; prev = None; i += 2
            w = None
            if special and i < len(tokens) and re.fullmatch(r"-?\d+", tokens[i]):
                w = int(tokens[i]); i += 1
            continue
        if t == "(":
            j = tokens.index(")", i)
            vals = tokens[i + 1:j]
            num = lambda v: v == "*" or re.fullmatch(r"-?\d+", v) is not None
            if layer is None or len(vals) < 2 or not (num(vals[0]) and num(vals[1])) or (prev is None and "*" in vals[:2]):
                i = j + 1; continue          # a connection list "( inst pin )" or a malformed point: not routing
            x = prev[0] if vals[0] == "*" else int(vals[0])
            y = prev[1] if vals[1] == "*" else int(vals[1])
            if prev is not None and layer:
                hw = (w if w is not None else int(round(width_um.get(layer, 0.4) * dbu))) // 2
                a, b = min(prev[0], x), max(prev[0], x)
                c, d = min(prev[1], y), max(prev[1], y)
                keep(layer, a - hw, c - hw, b + hw, d + hw); stats["seg"] += 1
            prev = (x, y); i = j + 1; continue
        if t == "RECT" and i + 1 < len(tokens):
            isint = lambda v: re.fullmatch(r"-?\d+", v) is not None
            if tokens[i + 1] == "(":                       # routing RECT ( dx1 dy1 dx2 dy2 ) relative to the last point
                j = tokens.index(")", i + 2); v = tokens[i + 2:j]
                if prev and layer and len(v) == 4 and all(isint(a) for a in v):
                    dx0, dy0, dx1, dy1 = map(int, v)
                    keep(layer, prev[0] + dx0, prev[1] + dy0, prev[0] + dx1, prev[1] + dy1); stats["srect"] += 1
                i = j + 1; continue
            L = tokens[i + 1]                               # special RECT <layer> ( x y ) ( x y ), absolute
            try:
                a = tokens.index("(", i + 2); b = tokens.index(")", a); c = tokens.index("(", b); d = tokens.index(")", c)
                p0, p1 = tokens[a + 1:b], tokens[c + 1:d]
                if len(p0) >= 2 and len(p1) >= 2 and all(isint(x) for x in p0[:2] + p1[:2]):
                    keep(L, min(int(p0[0]), int(p1[0])), min(int(p0[1]), int(p1[1])), max(int(p0[0]), int(p1[0])), max(int(p0[1]), int(p1[1])))
                    stats["srect"] += 1
                i = d + 1
            except ValueError:
                i += 2
            continue
        if prev is not None and layer and re.match(r"(?i)^via", t):
            vb = via_boxes(t)
            if vb:
                for L, rs in vb.items():
                    for r in rs: keep(L, prev[0] + r[0], prev[1] + r[1], prev[0] + r[2], prev[1] + r[3])
                others = [L for L in vb if L != layer and L in width_um]
                if others: layer = others[-1] if others[-1] != layer else others[0]
            else:
                for L in PAD_LAYERS:
                    if L[1:] in t: keep(L, prev[0] - 200, prev[1] - 200, prev[0] + 200, prev[1] + 200)
            stats["via"] += 1; i += 1; continue
        i += 1

comps = []
with open(DEF, errors="replace") as fh:
    stmt = []
    for ln in fh:
        s = ln.strip()
        if s.startswith("UNITS DISTANCE MICRONS"):
            dbu = int(s.split()[3]); continue
        m = re.match(r"^(VIAS|NETS|SPECIALNETS|COMPONENTS)\s+\d+\s*;", s)
        if m: sect = m.group(1); stmt = []; continue
        if sect and s.startswith("END " + sect): sect = None; continue
        if not sect: continue
        stmt.append(s)
        if not s.endswith(";"): continue
        text = " ".join(stmt).replace("(", " ( ").replace(")", " ) "); stmt = []
        tok = text.split()
        if sect == "VIAS":
            name = tok[1]; boxes = {}
            for mm in re.finditer(r"\+ RECT (\S+) \( (-?\d+) (-?\d+) \) \( (-?\d+) (-?\d+) \)", text):
                boxes.setdefault(mm.group(1), []).append(tuple(int(mm.group(k)) for k in range(2, 6)))
            if boxes: defvias[name] = boxes
        elif sect in ("NETS", "SPECIALNETS"):
            if any(L in text for L in PAD_LAYERS):
                handle_route(tok, sect == "SPECIALNETS")
        elif sect == "COMPONENTS":
            mm = re.match(r"- (\S+) (\S+) .*\+ (?:PLACED|FIXED|COVER) \( (-?\d+) (-?\d+) \) (\S+)", text)
            if mm: comps.append((mm.group(1), mm.group(2), int(mm.group(3)), int(mm.group(4)), mm.group(5)))

# ---- macro LEF obstructions / pins on M8..M12 ----
macro = {}
for f in os.listdir(MDIR):
    if not f.endswith(".lef"): continue
    name = None; layer = None; rects = []; size = None
    for ln in open(os.path.join(MDIR, f), errors="replace"):
        s = ln.split()
        if not s: continue
        if s[0] == "MACRO": name = s[1]
        elif s[0] == "SIZE": size = (float(s[1]), float(s[3]))
        elif s[0] == "LAYER": layer = s[1]
        elif s[0] == "RECT" and layer in PAD_LAYERS:
            rects.append((layer,) + tuple(int(round(float(v) * 1000)) for v in s[1:5]))
    if name: macro[name] = rects
mm_used = 0
for inst, master, x, y, ori in comps:
    if master in macro:
        if ori != "N": raise SystemExit("macro %s orient %s not handled" % (inst, ori))
        for L, a, b, c, d in macro[master]:
            keep(L, x + a, y + b, x + c, y + d); mm_used += 1

# ---- contacts per obligation box ----
nets_out = {}; untied = []
for p in insts:
    ori = p.get("orient", "R0")
    ox, oy = [int(round(v * 1000)) for v in p["origin_um"]]
    dm = [S.place_rect(ori, ox, oy, W, H, m[1:]) for m in metal]
    for o in obl:
        for b in o["boxes"]:
            r = [int(round(v * 1000)) for v in b["bbox_um"]]
            pin = S.place_rect(ori, ox, oy, W, H, r)
            xc = (pin[0] + pin[2]) // 2
            colm = [m for m in dm if m[0] < xc + S.PAD_W // 2 + S.SP and m[2] > xc - S.PAD_W // 2 - S.SP]
            gs, ws = S.contacts(pin, o["net"], oy, oy + H, rows, stripes, metal=colm, domains=domains)
            gl, wl = S.contacts(pin, o["net"], oy, oy + H, rows, stripes, blocked_y=[(m[1], m[3]) for m in colm], domains=domains)
            res = "TIED" if gs else "NOT_TIED"
            if res != "TIED": untied.append((o["net"], b["layer"], b["bbox_um"], dict(ws)))
            nets_out.setdefault(o["net"], []).append(dict(layer=b["layer"], bbox_um=b["bbox_um"], result=res, partition=p["name"],
                contacts_strict=len(gs), contacts_slide=len(gl), skipped_strict=dict(ws), skipped_slide=dict(wl)))
me = os.path.abspath(__file__)
out = dict(schema="opentallas.pg_die_obligation.v1", block_type=TN, die_plan_sha256=plan_sha,
    tool="S81-DSDV-XSTREET pic2.py: FILE-DERIVED, NOT a stitched die build: tools/die_plan/die_pg_stack14.contacts() geometry (M14 pad rows, "
         "M13 stripes, edge rule, PHY domains) for every obligation box at the plan's die instance(s) of the type, against this block's own "
         "M8..M12 metal from its DEF + macro LEFs (strict mode decides TIED)",
    tool_sha=hashlib.sha256(open(me, "rb").read()).hexdigest(),
    stack_tool_sha=hashlib.sha256(open(os.path.join(STACK, "die_pg_stack14.py"), "rb").read()).hexdigest(),
    record_odb_sha256=pg.get("odb_sha256"), def_sha256=hashlib.sha256(open(DEF, "rb").read()).hexdigest(),
    block_instances_checked=len(insts), instances=[dict(name=p["name"], origin_um=p["origin_um"], orient=p.get("orient", "R0")) for p in insts],
    metal_shapes_in_columns=len(metal), def_stats=stats, macro_rects_used=mm_used,
    boxes=sum(len(v) for v in nets_out.values()), not_tied=len(untied),
    nets=[dict(net=n, boxes=v) for n, v in nets_out.items()])
json.dump(out, open(OUT, "w"), indent=1)
print("PIC2 instances %d boxes %d NOT_TIED %d metal %d def %s macro_rects %d plan %s" % (len(insts), out["boxes"], len(untied), len(metal), stats, mm_used, plan_sha[:12]))
for u in untied[:10]: print("PIC2 NOT_TIED", u)
