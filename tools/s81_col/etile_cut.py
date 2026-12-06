#!/usr/bin/env python3
"""etile_cut.py WORK K (or bf for BFTILE): cut ETILE cluster K out of a region netlist and prove the recomposition (COL-TILES 12-06, adapted from mkkind.py/gs.py/gw.py of SPINE-H10).

WORK = a mkkind.py work dir (kinds/<name>/work: patched parse.py/trace.py, ecut_<K>.json = member set of cluster K = 12 cores + owned relays, kitrtl/<region>_bound.sv).
Writes WORK/et_rtl_<K>/ot_s81_etcut_k<K>.sv + _bound.sv (the tile; ports i_*/o_* by net, names as gs.py), <region>_bound_recomposed.sv (region with the tile as instance
u_spine), ports.json, and WORK/proof_et<K>/ with the yosys elaborations and check_cut_equivalence.py result (cell/parameter/port-bit/net comparison; the checker also
rejects a mutation: a bit swap on a tile relay input).  Prints MEMBERS n, PROOF rc, and the ETILE variant signature. BFTILE uses WORK/bf_rtl and WORK/proof_bf.
  python3 etile_cut.py WORK K            (run with cwd anywhere; needs yosys: $OT_YOSYS or ~/.local/opentallas-tools/yosys-0.68/bin/yosys)"""
import glob, json, os, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from etile_variant import signature  # noqa: E402

W = os.path.abspath(sys.argv[1]); K = sys.argv[2]
os.chdir(W)
g = open("gs.py").read()
BF = K == "bf"
MEMBER_KEY = "BFTILE" if BF else "ETILE" + K
TOP = "ot_s81_bftile_cut" if BF else "ot_s81_etcut_k%s" % K
OUT = "bf_rtl" if BF else "et_rtl_%s" % K
member_stmt = re.compile(r"^members=set\(S\['spine'\]\); TOP='ot_s81_spine_\w+'$", re.M)
g, matched = member_stmt.subn(
    f"members=set(json.load(open('spine_members.json'))['tiles'][{MEMBER_KEY!r}]); TOP={TOP!r}", g
)
if matched != 1:
    raise ValueError("Expected one spine membership statement in gs.py")
rep = [("OUTD=Path('spine_rtl')", "OUTD=Path('%s')" % OUT),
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
g = g.replace(a2, "assert len(stmts)-len([s for s in stmts if not s])-len(surv)==len(members)+len(_gl),(len(removed),len(members),len(_gl))")
# the spine template names its TOP in the header text; the tile is a plain module
g = g.replace("SPINE = complement of BFTILE + 4 ETILE cuts (spine_members.json)", f"{MEMBER_KEY} cut (spine_members.json)")
open("etgs_%s.py" % K, "w").write(g)
r = subprocess.run([sys.executable, "-I", "etgs_%s.py" % K], capture_output=True, text=True, timeout=1500)
open("etgs_%s.out" % K, "w").write(r.stdout + r.stderr)
if r.returncode:
    print("GEN FAIL", r.stderr[-800:]); sys.exit(1)
print("MEMBERS", len(json.load(open("spine_members.json"))["tiles"][MEMBER_KEY]), r.stdout.strip().splitlines()[-1])
PR = "proof_bf" if BF else "proof_et%s" % K
if os.path.exists(PR):
    PR = tempfile.mkdtemp(prefix=PR + ".retry.", dir=".")
else:
    os.mkdir(PR)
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
open(PR + "/check.log", "w").write(r.stdout + r.stderr)
def _sig():
    return signature(open("%s/%s_bound.sv" % (OUT, TOP)).read())
if not BF:
    print("SIGNATURE", json.dumps(_sig(), sort_keys=True))
print("PROOF", PR, "rc", r.returncode, (r.stdout + r.stderr)[-500:].replace("\n", " "))
sys.exit(r.returncode)
