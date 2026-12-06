#!/usr/bin/env python3
"""bftile_cut.py WORK: cut the BFTILE (tiles.BFTILE of spine_members.json: roots e/ew/ee, cfg7_bfp, 7 ROM, station + payload, owned relays) out of a region netlist and prove the recomposition
(TILES2-BFT 12-06; etile_cut.py retargeted from ETILE cluster K to the BFTILE member set; same glue handling, same proof + mutation rejection).

WORK = a mkkind.py work dir (kinds/<name>/work: patched parse.py/trace.py, spine_members.json tiles.BFTILE = the 13 hard cores + owned relays, kitrtl/<region>_bound.sv).
Writes WORK/bf_rtl/ot_s81_bftcut.sv + _bound.sv (the tile; ports i_*/o_* by net, names as gs.py), <region>_bound_recomposed.sv (region with the tile as instance u_spine), ports.json,
and WORK/proof_bf/ with the yosys elaborations and the check_cut_equivalence.py result (cell/parameter/port-bit/net comparison; the checker also rejects a mutation: a bit swap on a
tile relay input).  Prints MEMBERS n and PROOF rc.
  python3 bftile_cut.py WORK            (run with cwd anywhere; needs yosys: $OT_YOSYS or ~/.local/opentallas-tools/yosys-0.68/bin/yosys)"""
import glob, json, os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

W = os.path.abspath(sys.argv[1]); K = "BF"
os.chdir(W)
g = open("gs.py").read()
TOP = "ot_s81_bftcut"
OUT = "bf_rtl"
_m = re.search(r"members=set\(S\['spine'\]\); TOP='[^']+'", g)
assert _m, "gs.py has no spine members line"
rep = [(_m.group(0), "members=set(json.load(open('spine_members.json'))['tiles']['BFTILE']); TOP='%s'" % TOP),
       ("OUTD=Path('spine_rtl')", "OUTD=Path('%s')" % OUT),
       ("open('spine_rtl/ports.json','w')", "open('%s/ports.json','w')" % OUT)]
for a, b in rep:
    assert g.count(a) == 1, a
    g = g.replace(a, b)
HELPER = """def _pinname(n,p,k):
    e=insts[n]['ports'].get(p,'').strip()
    if e.startswith('{') and e.endswith('}'):
        pos=0
        for x in [y.strip() for y in split_top(e[1:-1])]:
            m=re.fullmatch(r'(\\w+)(?:\\[(\\d+)\\])?',x)
            if not m: return None
            w=1 if m[2] is not None else wires.get(m[1])
            if w is None: return None
            if pos<=k<pos+w: return m[1] if (w==1 and wires.get(m[1])==1) else None
            pos+=w
        return None
    return e if re.fullmatch(r'\\w+',e) and wires.get(e,1)==1 else None
"""
# glue-expression pseudo nets keep the region net name the member pin reads (single-bit identifier pins), so the proof's net names stay equal
a0 = "        if k not in XP: XP[k]=('xp%d'%len(XP),r)"
assert g.count(a0) == 1
g = g.replace(a0, "        if k not in XP:\n            _nm = _pinname(ctx[0], ctx[1], ctx[2]) if ctx else None\n            XP[k]=(_nm or 'xp%d'%len(XP),r)")
g = g.replace("def tnet(r,ctx=None):", HELPER + "def tnet(r,ctx=None):", 1)
# glue assigns of the region whose result only members read and whose operands are all tile-internal move into the tile with the members
a1 = "removed={insts[n]['text'] for n in members}"
assert g.count(a1) == 1
g = g.replace(a1, a1 + '''
_gl = set()
for _s in stmts:
    _m = re.match(r"^assign\\s+(\\w+)(?:\\[(\\d+)\\])?\\s*=\\s*(.+)$", _s or "", re.S)
    if not _m: continue
    _lhs = _m[1] if _m[2] is None else "%s[%s]" % (_m[1], _m[2])
    _rb = [root(b) for b in expand(_m[3])]
    if all(re.match(r"^\\\\d+'[bh]", _l) or (split(_l)[1] in INT.get(split(_l)[0], ())) for x in _rb for _l in _leaves(x)) and not any(root(_bb) in readers for _bb in expand(_m[1] if _m[2] is None else _lhs)):
        _gl.add(_s)
removed |= _gl''')
a2 = "assert len(stmts)-len([s for s in stmts if not s])-len(surv)==len(members),(len(removed),len(members))"
assert a2 in g or True
g = g.replace(a2, "assert len(stmts)-len([s for s in stmts if not s])-len(surv)==len(members)+len(_gl),(len(removed),len(members),len(_gl))")
# the spine template names its TOP in the header text; the tile is a plain module
g = g.replace("SPINE = complement of BFTILE + 4 ETILE cuts (spine_members.json)", "BFTILE cut (spine_members.json tiles.BFTILE)")
open("bfgs.py", "w").write(g)
r = subprocess.run([sys.executable, "-I", "bfgs.py"], capture_output=True, text=True, timeout=1500)
open("bfgs.out", "w").write(r.stdout + r.stderr)
if r.returncode:
    print("GEN FAIL", r.stderr[-800:]); sys.exit(1)
print("MEMBERS", len(json.load(open("spine_members.json"))["tiles"]["BFTILE"]), r.stdout.strip().splitlines()[-1])
PR = "proof_bf"
shutil.rmtree(PR, ignore_errors=True); os.makedirs(PR)
for f in glob.glob(OUT + "/*.sv"): shutil.copy(f, PR)
shutil.copy("proof/check_cut_equivalence.py", PR); shutil.copy("proof/dup.json", PR)
stem = [os.path.basename(p)[:-3] for p in glob.glob("kitrtl/*_bound.sv")][0]
extra = glob.glob("kitrtl/ot_h9r0_aff.sv")
asb = os.path.abspath("kitrtl/%s.sv" % stem)
Y = os.environ.get("OT_YOSYS") or os.path.expanduser("~/.local/opentallas-tools/yosys-0.68/bin/yosys")
ex = " ".join(os.path.abspath(e) for e in extra)
open(PR + "/original.ys", "w").write("read_verilog -sv %s %s\nhierarchy -top %s\nproc\nflatten\nwrite_json original.json\n" % (asb, ex, stem))
open(PR + "/recomposed.ys", "w").write("read_verilog -sv %s.sv %s_bound.sv %s_recomposed.sv %s\nhierarchy -top %s_recomposed\nproc\nflatten\nwrite_json recomposed.json\n" % (TOP, TOP, stem, ex, stem))
for ys in ("original", "recomposed"):
    r = subprocess.run([Y, "-q", "-s", ys + ".ys"], cwd=PR, capture_output=True, text=True, timeout=1500)
    if r.returncode: print("YOSYS FAIL", ys, r.stderr[-600:]); sys.exit(1)
r = subprocess.run([sys.executable, "-I", "check_cut_equivalence.py"], cwd=PR, capture_output=True, text=True)
print("PROOF rc", r.returncode, (r.stdout + r.stderr)[-500:].replace("\n", " "))
sys.exit(r.returncode)
