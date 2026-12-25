"""Structural ECO equivalence of two routed/placed databases (LEC-NEW 2026-12-06).

    BEFORE=a.odb AFTER=b.odb OUT=result.json openroad -no_init -exit -python eco_struct_equiv.py
    (wrapper: eco_struct_equiv_run.sh BEFORE.odb AFTER.odb OUTDIR, docker + read-only mounts; launch through ot-run)

Generalises the CODEX2-HEAD check (identical instance/pin comparison with only identity buffers): every signal net is
reduced to its logical driver by contracting non-inverting buffers (BUF*, HB*), inverters (INV*, CKINVDC*; parity kept)
and tie cells (constants) on BOTH sides.  Then every instance present in both databases must be the same cell family
(drive strength / VT may differ = resize) and every input pin and every output port must see the same logical driver
(instance/pin or port, by NAME of the driver, so net renames do not matter) with the same polarity.
Proves: AFTER == BEFORE as a netlist, up to buffer/inverter-pair insertion or removal, clock or data retaps inside one
buffer tree, resizes and net renames.  It does NOT compare against RTL, and it cannot certify cloning or restructuring.
Recognised declared (non-equivalent) change classes are only CLASSIFIED, never passed:
  latch_bypass  a pin that read latch L/Q now reads what L/D read
  rank_plus1    a pin that read K now reads a NEW flop whose D reads K (one added register stage)
  rank_plus1_via_new_latch   the same with NEW transparent latch(es) between the new flop and the pin (lockup latch)
  new_latch_only             a pin that read K now reads K through NEW transparent latch(es) only
Verdict: EQUIVALENT | DIFFERENT_DECLARED (every difference in a recognised class) | DIFFERENT.
"""
import collections, json, os, re, sys, time

FAM = re.compile(r"^(.*?)x[0-9p]+f?_ASAP7_75t_(R|L|SL|SRAM)$")
SYM = re.compile(r"^(AND|OR|NAND|NOR|XOR|XNOR)[2-5]$")
def fam(m):
    g = FAM.match(m)
    return g.group(1) if g else m
def kind(f, pins):
    if set(pins) == {"A", "Y"}:
        if f in ("BUF", "HB1", "HB2", "HB3", "HB4"): return "buf"
        if f in ("INV", "CKINVDC"): return "inv"
    if f == "TIEHI": return "c1"
    if f == "TIELO": return "c0"
    return "cell"

def extract(path):
    import odb
    t = time.time()
    db = odb.dbDatabase.create(); odb.read_db(db, path)
    blk = db.getChip().getBlock()
    insts, drv, nload = {}, collections.defaultdict(list), collections.Counter()
    for i in blk.getInsts():
        pins = {}
        for it in i.getITerms():
            mt = it.getMTerm()
            if mt.getSigType() in ("POWER", "GROUND"): continue
            n = it.getNet()
            pins[mt.getName()] = (mt.getIoType(), n.getName() if n else None)
        if not pins: continue
        m = i.getMaster().getName(); f = fam(m)
        insts[i.getName()] = (m, f, kind(f, pins), pins)
    ports = {}
    for b in blk.getBTerms():
        if b.getSigType() in ("POWER", "GROUND"): continue
        n = b.getNet()
        ports[b.getName()] = (b.getIoType(), n.getName() if n else None)
        if b.getIoType() in ("INPUT", "INOUT") and n: drv[n.getName()].append(("P", b.getName()))
    for name, (m, f, k, pins) in insts.items():
        for p, (io, n) in pins.items():
            if n is None: continue
            if io == "OUTPUT": drv[n].append(("I", name, p))
            else: nload[n] += 1
    odb.dbDatabase.destroy(db)
    return dict(insts=insts, ports=ports, drv=drv, nload=nload, load_s=round(time.time() - t, 1))

def keyer(d):
    insts, drv, memo = d["insts"], d["drv"], {}
    def key(net):
        chain, par, n = [], 0, net
        while True:
            if n is None: r = (("N",), 0); break
            if n in memo: r = memo[n]; break
            if any(n == c for c, _ in chain): r = (("LOOP", n), 0); break
            ds = drv.get(n, [])
            if len(ds) != 1:
                r = ((("U",) if not ds else ("M",) + tuple(sorted(map(str, ds)))), 0); memo[n] = r; break
            x = ds[0]
            if x[0] == "P": r = (x, 0); memo[n] = r; break
            m, f, k, pins = insts[x[1]]
            if k == "c1": r = (("C", 1), 0); memo[n] = r; break
            if k == "c0": r = (("C", 0), 0); memo[n] = r; break
            if k in ("buf", "inv"):
                chain.append((n, 1 if k == "inv" else 0)); n = pins["A"][1]; continue
            r = (x, 0); memo[n] = r; break
        base, p = r
        for c, inv in reversed(chain):
            p ^= inv; memo[c] = (base, p)
        return memo.get(net, r)
    return key

def compare(B, A, before="", after=""):
    """B, A: extract() dicts (insts, ports, drv, load_s) -> result dict (opentallas.eco_struct_equiv.v1)."""
    t0 = time.time()
    kb, ka = keyer(B), keyer(A)
    bi, ai = B["insts"], A["insts"]
    stat = collections.Counter(); mism = []; resized = collections.Counter(); perm = 0
    for side, x, y in (("added", ai, bi), ("removed", bi, ai)):
        for n, (m, f, k, pins) in x.items():
            if n not in y: stat["%s_%s" % (side, k)] += 1; stat["%s:%s" % (side, m)] += 1
    same_src = collections.Counter(); rank_src = collections.Counter(); decl_grp = collections.defaultdict(collections.Counter); declared = collections.Counter(); decl_ex = collections.defaultdict(list); rank_clk = collections.Counter()
    def classify(name, pin, kB, kA):
        # latch bypass: before read L/Q, after reads what L/D read (before)
        (bb, bp), (ab, ap) = kB, kA
        if bb[0] == "I" and bb[1] in bi and bi[bb[1]][1][:3] in ("DLL", "DHL") and "D" in bi[bb[1]][3]:
            kd = kb(bi[bb[1]][3]["D"][1])
            if (kd[0], kd[1] ^ bp ^ (1 if bb[2] == "QN" else 0)) == (ab, ap): return "latch_bypass", bb[1]
        # NEW transparent latches (lockup / hold latches added by the ECO) in front of the pin are stepped through (D -> Q)
        nl = 0
        while ab[0] == "I" and ab[1] not in bi and ab[1] in ai and ai[ab[1]][1][:3] in ("DLL", "DHL") and "D" in ai[ab[1]][3] and nl < 4:
            kd = ka(ai[ab[1]][3]["D"][1]); ab, ap = kd[0], kd[1] ^ ap ^ (1 if ab[2] == "QN" else 0); nl += 1
        if nl and (ab, ap) == (bb, bp): return "new_latch_only", kA[0][1]
        # rank: after reads NEW flop F (not in before), F.D (after) reads what the pin read before
        if ab[0] == "I" and ab[1] not in bi and ab[1] in ai and ai[ab[1]][1].startswith(("DFF", "SDF", "ASYNC_DFF")) and "D" in ai[ab[1]][3]:
            kd = ka(ai[ab[1]][3]["D"][1])
            if (kd[0], kd[1] ^ ap ^ (1 if ab[2] == "QN" else 0)) == (bb, bp):
                ck = [p for p in ai[ab[1]][3] if p.startswith("CLK")]
                own = [p for p in ai[name][3] if p.lower().startswith(("clk", "ck"))] if name in ai else []
                same = bool(ck and own and ka(ai[ab[1]][3][ck[0]][1]) == ka(ai[name][3][own[0]][1]))
                rank_clk["same_clock_root_as_sink" if same else "clock_root_not_compared_or_differs"] += 1
                return ("rank_plus1_via_new_latch" if nl else "rank_plus1"), ab[1]
        return None, None
    for name, (m, f, k, pins) in bi.items():
        if name not in ai or k != "cell": continue
        m2, f2, k2, pins2 = ai[name]
        stat["common_cells"] += 1
        if f2 != f or set(pins2) != set(pins):
            mism.append(dict(cls="master", inst=name, before=m, after=m2)); continue
        if m2 != m: resized["%s -> %s" % (m, m2)] += 1
        bad = []
        for p, (io, n) in pins.items():
            if io == "OUTPUT": continue
            stat["compared_pins"] += 1
            x, y = kb(n), ka(pins2[p][1])
            if x != y: bad.append((p, x, y))
            else: same_src[x[0]] += 1
        if bad and SYM.match(f):
            ins = [p for p, (io, n) in pins.items() if io != "OUTPUT"]
            if sorted(map(str, (kb(pins[p][1]) for p in ins))) == sorted(map(str, (ka(pins2[p][1]) for p in ins))):
                perm += 1; bad = []
        for p, x, y in bad:
            c, via = classify(name, p, x, y)
            if c:
                declared[c] += 1
                if c.startswith("rank"): rank_src[x[0]] += 1
                decl_grp[c][re.sub(r"\\?\[\d+\\?\]", "[*]", name) + "/" + str(p)] += 1
                if len(decl_ex[c]) < 20: decl_ex[c].append(dict(inst=name, pin=p, via=via))
            else: mism.append(dict(cls="pin", inst=name, pin=p, before=str(x), after=str(y)))
    if set(B["ports"]) != set(A["ports"]):
        mism.append(dict(cls="ports", only_before=sorted(set(B["ports"]) - set(A["ports"]))[:20], only_after=sorted(set(A["ports"]) - set(B["ports"]))[:20]))
    for pn, (io, n) in B["ports"].items():
        if pn not in A["ports"] or io == "INPUT": continue
        stat["compared_ports"] += 1
        x, y = kb(n), ka(A["ports"][pn][1])
        if x != y:
            c, via = classify(pn, None, x, y)
            if c: declared[c] += 1
            else: mism.append(dict(cls="port", port=pn, before=str(x), after=str(y)))
    # a source whose loads are only partly ranked: some consumers see it one cycle later, others (common cells, unchanged pin) do not
    partial = {str(k): [v, same_src[k]] for k, v in rank_src.items() if same_src.get(k)}
    verdict = "DIFFERENT" if mism else ("DIFFERENT_DECLARED" if declared else "EQUIVALENT")
    out = dict(schema="opentallas.eco_struct_equiv.v1", verdict=verdict, before=before, after=after,
               method="driver identity after buffer/inverter/tie contraction; same-name instances same family; resizes allowed",
               mismatches=len(mism), mismatch_classes=dict(collections.Counter(x["cls"] for x in mism)), mismatch_examples=mism[:40],
               declared=dict(declared), declared_examples=dict(decl_ex), declared_groups={k: dict(v) for k, v in decl_grp.items()}, rank_clock=dict(rank_clk), rank_sources=len(rank_src), rank_sources_partial=len(partial), rank_sources_partial_examples=dict(sorted(partial.items())[:30]),
               input_permutations=perm, resized=sum(resized.values()), resized_top=dict(resized.most_common(15)),
               counts={k: v for k, v in stat.items() if ":" not in k},
               added_masters=dict(collections.Counter({k[6:]: v for k, v in stat.items() if k.startswith("added:")}).most_common(25)),
               removed_masters=dict(collections.Counter({k[8:]: v for k, v in stat.items() if k.startswith("removed:")}).most_common(25)),
               before_insts=len(bi), after_insts=len(ai), load_s=[B.get("load_s"), A.get("load_s")], wall_s=round(time.time() - t0, 1))
    return out

def main():
    out = compare(extract(os.environ["BEFORE"]), extract(os.environ["AFTER"]), os.environ["BEFORE"], os.environ["AFTER"])
    s = json.dumps(out, indent=1, sort_keys=True)
    if os.environ.get("OUT"):
        open(os.environ["OUT"], "w").write(s + "\n")
    print("ECO_STRUCT_EQUIV", out["verdict"], json.dumps({k: out[k] for k in ("mismatches", "declared", "resized", "input_permutations", "counts", "wall_s")}, sort_keys=True))
    # exit status: 0 EQUIVALENT, 1 DIFFERENT, 4 DIFFERENT_DECLARED (declared change: check against its spec)
    sys.exit({"EQUIVALENT": 0, "DIFFERENT_DECLARED": 4}.get(out["verdict"], 1))

if __name__ != "eco_struct_equiv":      # openroad -python runs the file as a script; the test imports it by name
    main()
