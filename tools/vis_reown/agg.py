#!/usr/bin/env python3
"""VIS-REOWN aggregation (COORD 11-25 04:5x): keep VIS-COVERAGE / VIS-CAUSES / census current from lane verdicts.
  agg.py stage [--commit]   add/refresh VIS-COVERAGE column 11 'stage' from the census state (furthest checkpoint reached by the
                            row's current-plan kit): SIGNOFF|ROUTE|GRT|PLACE|- ; rows whose stage a lane already set to PLAN|GP keep it
                            unless the census shows a later stage.
"""
import json, os, re, subprocess, sys
COORD = os.path.expanduser("~/coord"); REL = "lanes/VIS-COVERAGE.tsv"
STATE = "/srv/opentallas-scratch2/claude/vis-reown/census/state.json"
DIE = {"qwen_compute": "QC", "qwen_kvsys": "KV", "s81": "S81", "s81_head": "HEAD"}
ORDER = ["-", "PLAN", "GP", "PLACE", "GRT", "ROUTE", "SIGNOFF"]
NOTE = " Column 11 stage (VIS-REOWN 11-25, COORD 04:3x): furthest checkpoint of the row's current-plan kit -" \
       " PLAN (plan render) | GP (post-global-placement) | PLACE | GRT | ROUTE | SIGNOFF | - ; VIS-REOWN agg.py refreshes it, lanes may set PLAN/GP."

def kit_stage(e):
    st = e.get("status"); cw = str(e.get("chain_why") or "")
    for tag, val in (("chain signoff", "SIGNOFF"), ("chain route", "ROUTE"), ("chain grt", "GRT")):
        if cw.startswith(tag):
            return val
    if st in ("HAS-GRT", "WAIT-ROUTE", "CENSUS-RUNNING", "CENSUS-DONE", "NO-CONG"):
        return "GRT"
    if st == "NO-GRT":
        return "PLACE"
    return "-"

def best(a, b):
    return a if ORDER.index(a) >= ORDER.index(b) else b

DBSTAGE = "/srv/opentallas-scratch2/claude/vis-reown/census/dbstage.json"
LIVE_HOSTS = ["intel1", "intel2", "epyc2", "epyc7", "epyc8", "epyc9", "epyc10", "epyc13", "epyc14", "intel3"]   # read-only ls; epyc3-6, epyc11, epyc12 terminated (P-TERMINATED-HOST-STILL-PROBED)
RUNDIE = {"qwen_compute": "QC", "qwen_kvsys": "KV", "s81": "S81", "s81_head": "HEAD"}
DISCOVER_PY = r"""
import glob, re, json
out = []
for B in glob.glob('/srv/opentallas-scratch*/claude'):
    pats = [B + '/kw43-wave-1109n/runs/*/kit-wave/*/*/items/*/gen/*/run/results/asap7/*/base/*.odb',
            B + '/kw43-wave-1109n/runs/*/kit-wave/*/*/items/*/attempt_*/gen/*/run/results/asap7/*/base/*.odb',
            B + '/kw43-wave-1109n/runs/*/kit-wave/*/*/private/*/*/gen/*/run/results/asap7/*/base/*.odb',
            B + '/ot-jobs/*/work/run/results/asap7/*/base/*.odb']
    for pat in pats:
        for f in glob.glob(pat):
            out.append(f)
print(json.dumps(out))
"""

def odb_stage(name):
    """DB file name -> checkpoint it proves the kit reached (sign-off is only ever the SIGNED row_status)"""
    if re.match(r"(6_final|5_2_route|5_route|5_3_fillcell)", name):
        return "ROUTE"
    if name.startswith("5_1_grt"):
        return "GRT"
    if re.match(r"(3_4|3_5|3_place|4_cts)", name):
        return "PLACE"
    if name.startswith("3_3_place_gp"):
        return "GP"
    return "-"

def db_path_key(path):
    """odb path -> (die or '?', type) ; type = gen/<type> dir (ot-jobs: dir name before -place-/-route-...)"""
    m = re.search(r"/runs/(\w+)/kit-wave/.*/gen/([^/]+)/run/results/", path)
    if m:
        return RUNDIE.get(m.group(1), m.group(1)), m.group(2)
    m = re.search(r"/ot-jobs/([^/]+?)-(?:place|route|grt|cts|geom|finish|sign\w*)-[^/]*/work/", path)
    return ("?", m.group(1)) if m else None

def db_discover(write=True):
    """hourly: ls every live host for kit DBs -> {die|type: furthest stage} in census/dbstage.json"""
    import ast
    res = {}
    for h in LIVE_HOSTS:
        p = subprocess.run(["timeout", "180", "ssh", "-o", "ConnectTimeout=20", "-o", "ControlPath=none", "-o", "BatchMode=yes", h, "python3 -I -"], input=DISCOVER_PY,
                           capture_output=True, text=True)
        try:
            paths = json.loads(p.stdout or "[]")
        except ValueError:
            paths = []
        for f in paths:
            k = db_path_key(f)
            if not k:
                continue
            kk = k[0] + "|" + re.sub(r"__r[0-9a-f]{6,}$", "", k[1])
            res[kk] = best(res.get(kk, "-"), odb_stage(os.path.basename(f)))
    if write and res:
        json.dump(res, open(DBSTAGE, "w"), indent=0, sort_keys=True)
    return res

def db_stage_index():
    """census/dbstage.json -> {(die, type): stage}; ot-jobs entries (die '?') resolve by the type's name prefix"""
    try:
        d = json.load(open(DBSTAGE))
    except Exception:
        return {}
    out = {}
    for kk, v in d.items():
        die, ty = kk.split("|", 1)
        die = die if die != "?" else die_of(ty)
        out[(die, ty)] = best(out.get((die, ty), "-"), v)
    return out

def die_of(name):
    n = name.lower()
    if re.match(r"(sle|slw|cb[fnx]|native|glue|tt_|coll|qc_|dp_s)", n):
        return "QC"
    if n.startswith("kv3"):
        return "KV"
    if n.startswith("hd_"):
        return "HEAD"
    return "S81"

def stage(commit):
    s = json.load(open(STATE)); cur = {}
    for k, e in s.items():
        if k.startswith("_") or e.get("status") in ("BASELINE", "MOVED"):
            continue
        key = (DIE.get(e["die"], e["die"]), e["item"])
        cur[key] = best(cur.get(key, "-"), kit_stage(e))
    for key, v in db_stage_index().items():               # COORD 11-25 08:0x (3): hand-set rows -> furthest stage the kit DB reached
        cur[key] = best(cur.get(key, "-"), v)
    p = os.path.join(COORD, REL); lines = open(p).read().split("\n"); n = 0; dist = {}
    for i, l in enumerate(lines):
        if not l:
            continue
        if l.startswith("#"):
            if "Column 11 stage" not in l:
                lines[i] = l + NOTE; n += 1
            continue
        f = l.split("\t")
        if f[0] == "die":
            if len(f) == 10:
                f.append("stage"); lines[i] = "\t".join(f); n += 1
            continue
        while len(f) < 11:
            f.append("-")
        old = f[10] or "-"
        new = "SIGNOFF" if f[8] == "SIGNED" else best(old if old in ORDER else "-", cur.get((f[0], f[1]), "-"))
        if new != old or len(l.split("\t")) < 11:
            f[10] = new; lines[i] = "\t".join(f); n += 1
        dist[f[10]] = dist.get(f[10], 0) + 1
    print("changed", n, "stage dist", dist)
    if n and commit:
        open(p, "w").write("\n".join(lines))
        subprocess.run(["bash", os.path.join(COORD, "bin/coord-commit.sh"), f"VIS-REOWN: VIS-COVERAGE stage column (col 11) refresh, {n} rows", REL], cwd=COORD)

if __name__ == "__main__":
    if sys.argv[1:2] == ["stage"]:
        stage("--commit" in sys.argv)

# ------------------------------------------------------------------ FP-<die>.tsv folding (schema as written by FP-CONVERGE-HEAD 03:56:
# header 'type', <check columns...>, 'visual', 'basis'; a cell starting FAIL / WARN / PASS / UNCHECKED / n/a; visual = PENDING|PASS|FAIL)
import glob, re, time, collections
AGG_STATE = "/srv/opentallas-scratch2/claude/vis-reown/census/agg_state.json"
CAUSES = "lanes/VIS-CAUSES.tsv"

def fp_rows():
    out = []
    for p in sorted(glob.glob(os.path.join(COORD, "lanes/FP-*.tsv"))):
        if not re.fullmatch(r"FP-(HEAD|KV|QC|S81|HBM)\.tsv", os.path.basename(p)):
            continue                                      # side files (-ROWS, -LEGROWS, -TAPDRIFT, -TREND) are work lists, not per-type verdicts
        die = os.path.basename(p)[3:-4]
        rows = [l.rstrip("\n").split("\t") for l in open(p, errors="replace") if l.strip() and not l.startswith("#")]
        if not rows or rows[0][0].strip().lower() != "type":
            continue
        hdr = [h.strip() for h in rows[0]]
        vis_cols = [i for i, h in enumerate(hdr) if h.lower().startswith(("visual", "verdict"))]
        vi = vis_cols[-1] if vis_cols else None           # latest visual iteration column
        bi = next((i for i, h in enumerate(hdr) if h.lower() in ("basis", "fails", "status")), None)
        skip = set(vis_cols) | {i for i, h in enumerate(hdr) if h.lower() in ("basis", "fails", "status", "iter", "family", "note", "clean")}
        for r in rows[1:]:
            t = r[0].strip()
            if not t or t.lower().startswith("other"):
                continue
            m = re.fullmatch(r"(\w+)\((_\w+)\)", t)
            types = [m.group(1), m.group(1) + m.group(2)] if m else [t]
            fails = [hdr[i] for i in range(1, len(r)) if i not in skip and i < len(hdr) and r[i].strip().upper().startswith("FAIL")]
            warns = [hdr[i] for i in range(1, len(r)) if i not in skip and i < len(hdr) and r[i].strip().upper().startswith("WARN")]
            v0 = r[vi].strip().upper() if vi is not None and vi < len(r) else ""
            vis = "FAIL" if v0.startswith("FAIL") else "PASS" if v0.startswith("PASS") else "PENDING"
            basis = r[bi].strip() if bi is not None and bi < len(r) else ""
            for ty in types:
                out.append(dict(die=die, type=ty, fails=fails, warns=warns, visual=vis, basis=basis, src=os.path.basename(p)))
    return out

NOT_VERDICT = ("RENDERING", "RENDERED", "FAILED", "GONE", "NOT-RUN", "STATUS")
TAG_RE = re.compile(r"\[(?:FP-[\w-]+\.tsv|VIS-QUEUE) [^\]]*\]\s*")

def vq_key(q):
    """one key for a render (agreed with STAGE-PLATEAU 11-25 07:0x): kit dir + checkpoint; a verdict row with the same key resolves
    every RENDERED row of that key (verdicts are appended as new rows, the RENDERED row is not rewritten)"""
    return (q[7].rstrip("/"), q[3].upper())

def vq_pending(vqr, now):
    """RENDERED rows whose key has no verdict row -> [(row, age_s)]"""
    done = {vq_key(q) for q in vqr if q[5].strip().upper() not in NOT_VERDICT}
    out = {}
    for q in vqr:
        if q[5].strip().upper() == "RENDERED" and vq_key(q) not in done:
            k = vq_key(q)
            if k not in out or int(q[0]) < int(out[k][0]):
                out[k] = q
    return [(q, now - int(q[0])) for q in out.values()]

GENERIC = re.compile(r"^(work|gen|fw|sc|col|eco_\w+|s81_head_\w+|s81_[0-9a-f]{6,}_\w+|i\d+|vis_review|base)$")
TYPE_IN_TEXT = re.compile(r"\b((?:sle|slw|cb[fnx]|kv3|hd|col|slice|dsdv|serdes|s81sl|svc)_[A-Za-z0-9]\w*)")

def norm_name(n):
    """kit / render name -> coverage type spelling: '-' -> '_', drop _grt/_dump/_gp/_place, run stamp _<10 digits>, __r<hash> run segments"""
    n = re.sub(r"_(grt|dump|gp|place)$", "", n.replace("-", "_"))
    n = re.sub(r"_\d{10}$", "", n)
    return re.sub(r"__r[0-9a-f]{6,}(?=__|$)", "", n)

def variant_base(n):
    return re.split(r"__(?:cl|pv|r)[0-9a-f]{6,}", n, maxsplit=1)[0]

def vq_names(q):
    """candidate type names for a VIS-QUEUE row (COORD 11-25 08:0x (2)): its type column, then gen/<type> and ot-jobs/<type>-route-... in the
    render and kit paths, then the dir holding vis_review, then a type named in the review text; generic dir names (work, fw, eco_*, canary
    run names) are skipped"""
    names = [q[1]]
    for path in (q[4].split(":", 1)[-1], q[7] if len(q) > 7 else ""):
        names += re.findall(r"/gen/([^/]+)", path)
        names += re.findall(r"/ot-jobs/([^/]+?)-(?:place|route|grt|cts|geom|finish|sign\w*)-", path)
        m = re.search(r"/([^/]+)/vis_review(?:/|$)", path)
        if m:
            names.append(m.group(1))
    if len(q) > 8:
        names += TYPE_IN_TEXT.findall(q[8])[:1]
    out = []
    for n in names:
        n = norm_name(n.strip())
        if n and not GENERIC.match(n) and n not in out:
            out.append(n)
    return out

DIES = ("QC", "KV", "S81", "HEAD", "HBM")
# P-VIS-DIE-UNRESOLVED 11-29 (COORD 1.23): the die of a render comes from its TYPE (the VIS-COVERAGE tracker row of that type), then its owning lane's
# own die token, then its render path, before any guess from the item name.  SHARED-GATES 11-29 (2.27): the 1.23 fix mapped the tool lane TOOL-MULTIVT
# to KV, which sent every S81 / QC / HEAD render of that lane to KV.  A tool or pilot lane (TOOL-*, no die token in its name) works on every die, so its
# die is never read from the lane name; the type and the render path decide.
LANE_DIE_OVERRIDE = {}                                   # no lane name stands for a die unless it carries a die token (S81-*, KV-*, HEAD-*, QC-*)
PATH_DIE_RX = ((r"qwen_compute|/QC-", "QC"), (r"qwen_kvsys|/KV-|/kv-int-|(?<![a-z0-9])kv\d*_", "KV"),
               (r"s81_head|/HEAD-|/hd_", "HEAD"), (r"/runs/s81/|/S81-", "S81"))

def lane_die(lane):
    """owning-lane name -> die or None: KV-INT-R3 / FABLE-KV-PV-CLKRST -> KV, S81-* -> S81, HEAD-* / FP-CONVERGE-HEAD -> HEAD, QC-* / FAM-QC-* -> QC"""
    lane = (lane or "").strip().upper()
    if lane in ("", "-", "COORD", "?"):
        return None
    for k, d in LANE_DIE_OVERRIDE.items():
        if lane == k or lane.startswith(k + "-"):
            return d
    seg = re.split(r"[-_]", lane)
    hits = [x for x in seg if x in DIES]
    if "HEAD" in hits:
        return "HEAD"
    return hits[0] if hits else None

_TYPE_DIES = {"t": 0.0, "map": {}}

def type_dies(coord=None, now=None, ttl=600.0):
    """{type or variant base: {dies}} from the VIS-COVERAGE tracker (die column 1, type column 2), cached ttl s.  Empty when unreadable."""
    now = time.time() if now is None else now
    if coord is None and now - _TYPE_DIES["t"] < ttl and _TYPE_DIES["map"]:
        return _TYPE_DIES["map"]
    m = {}
    try:
        with open(os.path.join(coord or COORD, REL), errors="replace") as f:
            for ln in f:
                c = ln.rstrip("\n").split("\t")
                if ln.startswith("#") or len(c) < 2 or c[0] not in DIES:
                    continue
                for k in (c[1], variant_base(c[1])):
                    m.setdefault(k, set()).add(c[0])
    except OSError:
        pass
    if coord is None:
        _TYPE_DIES.update(t=now, map=m)
    return m

def type_die(name, table=None):
    """the die of a type name when the tracker lists it under exactly one die (also by variant base), else None"""
    t = type_dies() if table is None else table
    for k in (name, variant_base(name or ""), (name or "")[3:] if (name or "").startswith("ot_") else None):
        d = t.get(k) if k else None
        if d and len(d) == 1:
            return next(iter(d))
    return None

def resolve_die(q, name=None, table=None):
    """-> (die or None, rule): 1 explicit die column, 2 the type's tracker row, 3 the owning lane's die token, 4 render path / kit dir.
    None = no structural evidence (name guess next)"""
    if q[2] in DIES:
        return q[2], "die-column"
    d = type_die(q[1], table)
    if d:
        return d, "type " + q[1]
    d = lane_die(q[6] if len(q) > 6 else "")
    if d:
        return d, "owning-lane " + q[6]
    path = q[4] + " " + (q[7] if len(q) > 7 else "")
    for rx, dd in PATH_DIE_RX:
        if re.search(rx, path, re.I if dd == "KV" else 0):
            return dd, "render-path"
    return None, ""

_VD_SEEN = set()

def _vd_log(q, d, rule):
    k = (q[1], q[7] if len(q) > 7 else "", d, rule)
    if rule != "die-column" and k not in _VD_SEEN:
        _VD_SEEN.add(k)
        sys.stderr.write(f"VIS-DIE {q[1]} -> {d} by {rule}\n")

def vq_die(q, name):
    d, rule = resolve_die(q)
    if d:
        _vd_log(q, d, rule)
        return d
    d = die_of(name)
    _vd_log(q, d, "name-guess (last fallback)")
    return d

def vq_die_any(q):
    d, rule = resolve_die(q)
    if d:
        return d
    c = vq_names(q)
    d = die_of(c[0] if c else q[1])
    _vd_log(q, d, "name-guess (last fallback)")
    return d

def eff_owner(q):
    """COORD FLOW-0930 F-08: a render owned by COORD / nobody belongs to the die's FP-CONVERGE lane (lanes review, COORD does not)"""
    o = q[6].strip() if len(q) > 6 else ""
    return o if o not in ("", "-", "COORD", "?") else f"FP-CONVERGE-{vq_die_any(q)}"

def vq_owner_lists(vqr, now, min_age=3600):
    """{owner: [line, ...]} for landed renders with no verdict row older than min_age"""
    out = collections.defaultdict(list)
    for q, age in sorted(vq_pending(vqr, now), key=lambda x: -x[1]):
        if age > min_age:
            out[eff_owner(q)].append(f"{vq_die_any(q)} {q[1]} {q[3]} {int(age / 3600)}h{int(age % 3600 / 60):02d}m {q[4]}")
    return dict(out)

def vq_owners(commit, now=None):
    """hourly (COORD FLOW-0930 F-08): post each owning lane its list of renders >1 h with no verdict row"""
    now = now or time.time()
    vqr = [l.rstrip("\n").split("\t") for l in open(os.path.join(COORD, "lanes/VIS-QUEUE.tsv"), errors="replace")]
    vqr = [q for q in vqr if len(q) >= 8 and q[0].isdigit()]
    lists = vq_owner_lists(vqr, now)
    for own, items in sorted(lists.items()):
        die = items[0].split()[0]
        m = (f"RENDERS >1 h NO VERDICT [VIS-REOWN -> {own}; cc FP-CONVERGE-{die}] {len(items)} landed render(s) in lanes/VIS-QUEUE.tsv that you own have no "
             f"verdict row yet. Spawn your own Fable/Opus review and append the verdict row (same kit + checkpoint): " + " | ".join(items[:30]))
        print(m[:300])
        if commit:
            subprocess.run(["bash", os.path.join(COORD, "bin/post.sh"), "VIS-REOWN", m], cwd=COORD)
    return lists

def build_index(lines):
    idx = {}; base = {}
    for i, l in enumerate(lines):
        f = l.split("\t")
        if len(f) >= 10 and not l.startswith("#") and f[0] != "die":
            idx.setdefault((f[0], f[1]), []).append(i)
            base.setdefault((f[0], variant_base(f[1])), []).append(i)
    return idx, base

def rows_for_name(lines, idx, base, die, ty):
    """-> (row indexes, exact?) : exact type; then drop trailing '__' segments (kit run/variant suffix); then the sibling of the same
    variant base sharing the most leading segments (first such row; tag notes the kit name); [] when the tracker has no such type"""
    segs = ty.split("__")
    for k in range(len(segs), 0, -1):
        hit = idx.get((die, "__".join(segs[:k])))
        if hit:
            return hit, True
    sib = base.get((die, variant_base(ty)), [])
    if not sib:
        return [], False
    def common(i):
        o = lines[i].split("\t")[1].split("__"); c = 0
        while c < min(len(o), len(segs)) and o[c] == segs[c]:
            c += 1
        return c
    return [max(sib, key=lambda i: (common(i), -i))], False

def vq_map(lines, idx, base, q):
    """VIS-QUEUE row -> (row indexes, exact?, (die, name) of the best candidate)"""
    cands = vq_names(q)
    for n in cands:
        hit, ex = rows_for_name(lines, idx, base, vq_die(q, n), n)
        if hit:
            return hit, ex, (vq_die(q, n), n)
    n = cands[0] if cands else ""
    return [], False, (vq_die(q, n), n)

def missing_rows(lines, vqr, stamp):
    """coverage rows to add for verdict-carrying VIS-QUEUE renders of a type the tracker has no row for (named by the variant base).
    row_status PROBE-THROUGH = lbl_gate admits, which is what 'no row' (LBL-NOROW) already does, so launch gating is unchanged"""
    idx, base = build_index(lines); add = {}
    for q in vqr:
        if q[5].strip().upper() in NOT_VERDICT:
            continue
        hit, _, (die, n) = vq_map(lines, idx, base, q)
        if hit or not n:
            continue
        b = variant_base(n)
        add.setdefault((die, b), "\t".join([die, b, b, f"FP-CONVERGE-{die}", "-",
            f"VIS-REOWN agg {stamp}: row added for STAGE-PLATEAU VIS-QUEUE verdict(s); type was not in the tracker", "-", "-", "PROBE-THROUGH",
            stamp, "-"]))
    return list(add.values())

def merge_rows(lines, fp_list, vqr):
    """VIS-COVERAGE lines + FP rows + VIS-QUEUE rows -> (new lines, changed count, matched).  One tag per (row, source, stage):
    FP tag, [VIS-QUEUE GP ...], [VIS-QUEUE GRT ...]; several verdicts for one row and stage merge into one tag (newest first, deduped);
    a verdict mapped to a sibling variant (not the exact type) carries '@<kit type>'.
    Old tags are stripped first, so re-running on its own output changes nothing (idempotent)."""
    idx, base = build_index(lines)
    tags = {}; stage = {}
    for r in fp_list:
        for i in idx.get((r["die"], r["type"]), []):
            tg = f"[{r['src']} plan-check {'FAIL ' + ','.join(r['fails']) if r['fails'] else 'PASS'}; visual {r['visual']}]"
            tags.setdefault(i, {}).setdefault("0FP", []).append(tg)
            stage[i] = best(stage.get(i, "-"), "PLAN")
    matched = 0
    for q in sorted(vqr, key=lambda q: -int(q[0])):           # newest first
        v = q[5].strip().upper()
        if v in NOT_VERDICT:
            continue
        stg = "GP" if q[3].upper().startswith("PLACE") else "GRT"
        hit, ex, (_, nm) = vq_map(lines, idx, base, q); matched += bool(hit)
        for i in hit:
            tags.setdefault(i, {}).setdefault("1" + stg, []).append(v if ex else f"{v}@{nm}")
            stage[i] = best(stage.get(i, "-"), stg)
    out = list(lines); n = 0
    for i, l in enumerate(lines):                             # a tag this pass no longer derives (e.g. an old wrong mapping) is removed
        f = l.split("\t")
        if i not in tags and len(f) >= 10 and not l.startswith("#") and f[0] != "die" and TAG_RE.search(f[5]):
            f[5] = TAG_RE.sub("", f[5]).strip() or "-"
            out[i] = "\t".join(f); n += 1
    for i, src in tags.items():
        f = out[i].split("\t")
        while len(f) < 11:
            f.append("-")
        parts = []
        for k in sorted(src):
            vals = list(dict.fromkeys(src[k]))
            parts.append(" ".join(vals) if k == "0FP" else f"[VIS-QUEUE {k[1:]} {'+'.join(vals)}]")
        f[5] = (" ".join(parts) + " " + TAG_RE.sub("", f[5])).strip()
        f[10] = best(f[10] if f[10] in ORDER else "-", stage[i])
        out[i] = "\t".join(f)
        n += out[i] != lines[i]
    return out, n, matched

def census_by_type():
    s = json.load(open(STATE)); res = {}
    for k, e in s.items():
        if k.startswith("_") or e.get("status") in ("BASELINE", "MOVED"):
            continue
        key = (DIE.get(e["die"], e["die"]), e["item"])
        if e.get("verdict") in ("FAIL", "PROBE-PASS"):
            res.setdefault(key, []).append(e["verdict"])
    return res

def fp(commit):
    rows = fp_rows(); now = time.time()
    try:
        st = json.load(open(AGG_STATE))
    except Exception:
        st = {}
    seen = st.setdefault("first_seen", {}); flagged = st.setdefault("flagged", {})
    cen = census_by_type(); stale, disagree = [], []
    # VIS-COVERAGE: stage >= PLAN for every type the FP lane checked; visual verdict noted in col 6 prefix (row_status untouched:
    # it gates launches; only route/sign-off results move it)
    p = os.path.join(COORD, REL); orig = open(p).read().split("\n")
    vq = os.path.join(COORD, "lanes/VIS-QUEUE.tsv")         # STAGE-PLATEAU render queue: t type die checkpoint render status owner kit review
    vqr = [l.rstrip("\n").split("\t") for l in open(vq, errors="replace")] if os.path.exists(vq) else []
    vqr = [q for q in vqr if len(q) >= 8 and q[0].isdigit()]
    pings = collections.defaultdict(list)
    for q, age in vq_pending(vqr, now):
        kk = "VQ|" + q[7].rstrip("/") + "|" + q[3]
        if age > 1800 and flagged.get(kk + "|ping") != "ping":         # COORD 07:0x: >30 min unreviewed -> owner spawns its own review
            own = eff_owner(q); fpl = f"FP-CONVERGE-{vq_die_any(q)}"
            pings[", ".join(x for x in (own, fpl) if x) or "COORD"].append(f"{q[2]} {q[1]} {q[3]} render {q[4]} ({int(age / 60)} min)")
            flagged[kk + "|ping"] = "ping"
        if age > 3600 and flagged.get(kk) != "stale":
            stale.append(f"{q[2]} {q[1]} {q[3]} owner {q[6]} ({int(age / 60)} min since queued, {q[4].split(':')[0]})"); flagged[kk] = "stale"
    for r in rows:
        key = (r["die"], r["type"]); kk = "|".join(key)
        seen.setdefault(kk, now)
        c = cen.get(key, [])
        if r["visual"] == "PASS" and "FAIL" in c and flagged.get(kk) != "dis-pass":
            disagree.append(f"{r['die']} {r['type']}: lane visual PASS, census/route FAIL"); flagged[kk] = "dis-pass"
        if r["visual"] == "FAIL" and "PROBE-PASS" in c and flagged.get(kk) != "dis-fail":
            disagree.append(f"{r['die']} {r['type']}: lane visual FAIL, census/route PASS"); flagged[kk] = "dis-fail"
    os.environ["TZ"] = "America/Los_Angeles"; time.tzset()
    added = missing_rows(orig, vqr, time.strftime("%m-%d %H:%M"))
    base_lines = list(orig)
    if added:
        while base_lines and base_lines[-1] == "":
            base_lines.pop()
        base_lines += added + [""]
    lines, n, matched = merge_rows(base_lines, rows, vqr)
    n += len(added)
    nv = sum(1 for q in vqr if q[5].strip().upper() not in NOT_VERDICT)
    print("vq rows added", len(added), [a.split("\t")[:2] for a in added])
    print(f"vq verdict rows matched to coverage {matched}/{nv}")
    # VIS-CAUSES: regenerate the FP section (plan-check failures found before build)
    cp = os.path.join(COORD, CAUSES); ct = open(cp).read().split("\n")
    keep = [l for l in ct if not l.split("\t")[-1].startswith("FP-PLAN-CHECK") and not l.startswith("# FP section")]
    while keep and keep[-1] == "":
        keep.pop()
    fpl = ["# FP section (VIS-REOWN agg.py from lanes/FP-<die>.tsv): plan checks that FAIL before build; kit '-', visible PLAN, basis FP-PLAN-CHECK <file>"]
    for r in rows:
        if r["fails"]:
            fpl.append("\t".join([r["die"], r["type"], "-", "FP:" + "+".join(r["fails"]), "plan check FAIL: " + ", ".join(r["fails"]),
                                  "visual " + r["visual"], "PLAN", r["basis"] or "-", "FP-PLAN-CHECK " + r["src"]]))
    newc = "\n".join(keep + fpl) + "\n"
    changed_c = newc != "\n".join(ct)
    print("pings", dict(pings))
    print("fp rows", len(rows), "cov changed", n, "causes changed", changed_c, "stale", stale, "disagree", disagree)
    if commit:
        files = []
        if n:
            open(p, "w").write("\n".join(lines)); files.append(REL)
        if changed_c:
            open(cp, "w").write(newc); files.append(CAUSES)
        if files:
            subprocess.run(["bash", os.path.join(COORD, "bin/coord-commit.sh"), f"VIS-REOWN agg: FP verdicts -> {', '.join(files)}"] + files, cwd=COORD)
        for to, items in pings.items():
            subprocess.run(["bash", os.path.join(COORD, "bin/post.sh"), "VIS-REOWN",
                            f"REVIEW NEEDED [VIS-REOWN -> {to}; cc STAGE-PLATEAU] Landed render(s) with no verdict after 30 min. Please spawn your own Fable/Opus review now and append the verdict row to lanes/VIS-QUEUE.tsv (same kit + checkpoint): " + "; ".join(items)], cwd=COORD)
        if stale or disagree:
            msg = "AGG FLAGS [VIS-REOWN -> COORD] " + ("No visual verdict after 1 h: " + "; ".join(stale) + ". " if stale else "") + \
                  ("Lane verdict disagrees with the gate: " + "; ".join(disagree) + "." if disagree else "")
            subprocess.run(["bash", os.path.join(COORD, "bin/post.sh"), "VIS-REOWN", msg], cwd=COORD)
        json.dump(st, open(AGG_STATE, "w"))

if __name__ == "__main__" and sys.argv[1:2] == ["fp"]:
    fp("--commit" in sys.argv)

# ------------------------------------------------------------------ hourly (COORD 11-25 08:0x rulings 3 + 5)
def fp_stale(commit, now=None):
    """each FP-<die>.tsv not updated (hub git commit time) for >2 h -> post straight to FP-CONVERGE-<die>; cc COORD only past 4 h"""
    now = now or time.time(); msgs = []
    for die in ("HEAD", "KV", "QC", "S81"):
        rel = f"lanes/FP-{die}.tsv"
        if not os.path.exists(os.path.join(COORD, rel)):
            continue                                      # P-FP-LEDGER-IDLE 11-29: a retired ledger (lanes/retired/FP-ledgers-1129) is not stale; git log of a moved file would nag forever
        p = subprocess.run(["git", "log", "-1", "--format=%ct", "--", rel], cwd=COORD, capture_output=True, text=True)
        untracked = ""
        try:
            t = int(p.stdout.strip())
        except ValueError:
            if not os.path.exists(os.path.join(COORD, rel)):
                continue
            t = int(os.path.getmtime(os.path.join(COORD, rel)))
            untracked = (" NOTE: the file exists on the hub but was never committed (git: untracked), so no other lane or host sees it; "
                         "commit it with bash bin/coord-commit.sh \"msg\" " + rel + ".")
        age = (now - t) / 3600
        if untracked and age <= 2:
            msgs.append(f"FP-{die}.tsv not committed [VIS-REOWN -> FP-CONVERGE-{die}]{untracked}")
            continue
        if age <= 2:
            continue
        os.environ["TZ"] = "America/Los_Angeles"; time.tzset()
        cc = "; cc COORD" if age > 4 else ""
        msgs.append(f"FP-{die}.tsv stale >2 h [VIS-REOWN -> FP-CONVERGE-{die}{cc}] {rel} last updated {time.strftime('%m-%d %H:%M', time.localtime(t))} "
                    f"({age:.1f} h ago). Please log your current per-type plan-check + visual verdicts there (VIS-REOWN aggregates VIS-COVERAGE / "
                    f"VIS-CAUSES from it), or post why the file is idle.{untracked}")
    for m in msgs:
        print(m)
        if commit:
            subprocess.run(["bash", os.path.join(COORD, "bin/post.sh"), "VIS-REOWN", m], cwd=COORD)
    return msgs

if __name__ == "__main__" and sys.argv[1:2] == ["vqowners"]:
    vq_owners("--commit" in sys.argv)

if __name__ == "__main__" and sys.argv[1:2] == ["fpstale"]:
    fp_stale("--commit" in sys.argv)

if __name__ == "__main__" and sys.argv[1:2] == ["dbstage"]:
    r = db_discover(write=True)
    print("db kits", len(r), collections.Counter(r.values()))
    stage("--commit" in sys.argv)
