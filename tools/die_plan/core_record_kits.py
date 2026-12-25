#!/usr/bin/env python3
"""core_record_kits.py INV.json EFF.json|- TOOLS OUTDIR [module ...]   (env BIND = bind out dir, to rank sources)
One lec.py kit per (hard core, parent define set, parent parameter set): the RTL the PARENTS are elaborated against.
The record netlist is added as <kit>/netlist.v by the caller."""
import hashlib, json, os, re, shutil, sys
from pathlib import Path
inv_p, eff_p, tools, out = sys.argv[1:5]; only = set(sys.argv[5:])
sys.path.insert(0, tools)
import view_define_check as V
import param_wrap as PW
inv = json.load(open(inv_p)); base = Path(inv["base"])
eff = json.load(open(eff_p))["params"] if eff_p != "-" else {}
LABELS = {"INSTANCE", "MB", "INST", "NAME"}
mod, info = V.rtl_index(base)
INC = re.compile(r'^\s*`include\s+"([^"]+)"', re.M)
PKGDEF = re.compile(r"^\s*package\s+(?:automatic\s+|static\s+)?(\w+)", re.M)
PKGUSE = re.compile(r"\b(\w+)::")
allf = [p for p in (base / "rtl").rglob("*") if p.suffix in (".sv", ".v", ".svh", ".vh")]
byname, pkgs = {}, {}
for p in allf:
    byname.setdefault(p.name, []).append(p)
for p in allf:
    if p.suffix in (".sv", ".v") and ("pkg" in p.name):
        for m in PKGDEF.findall(p.read_text(errors="replace")):
            pkgs.setdefault(m, p)
memdir = {}
for lib in (base / "physical").rglob("*.lib"):
    if "memory_macros" in str(lib):
        memdir.setdefault(lib.parent.name, []).append(lib)
BODIES, DEFS, OWN = {}, {}, {}
BODY2 = re.compile(r"^[ \t]*(?:\(\*.*?\*\)[ \t\n]*)*(?:module|macromodule)\s+(\w+)(.*?)^\s*endmodule\b", re.M | re.S)
def bodies(f):
    if f not in BODIES:
        t = V.COMMENT.sub(" ", f.read_text(errors="replace"))
        BODIES[f] = {b.group(1): set(V.WORD.findall(b.group(2))) for b in BODY2.finditer(t)}
    return BODIES[f]
for p in sorted(allf):
    if p.suffix in (".sv", ".v") and not p.name.endswith(("_bb.v", "_bb.sv")):
        for m in bodies(p):
            DEFS.setdefault(m, []).append(p)
BINDF = []
bf = os.environ.get("BIND")
if bf:
    for n in ("bind.f", "portbind.f"):
        if (Path(bf) / n).is_file():
            BINDF += (Path(bf) / n).read_text().split()
try:
    BINDF += [str(base / x) for x in json.load(open(inv["asbuilt"])).get("prefer", [])]
except (OSError, ValueError):
    pass
def tail(x):
    x = str(x)
    return x[x.index("/rtl/"):] if "/rtl/" in x else x
BINDT = {tail(x) for x in BINDF}
BAD = re.compile(r"phys|model|stub|mut|endpoint|_tb|/test|/tb/|experimental|prov")
def rank(m, f):
    return (tail(f) not in BINDT, f.stem != m, bool(BAD.search(str(f))), len(bodies(f)), str(f))
def sources(top, topfile=None):
    files, libs, have, todo, seen = [], [], {}, [top], set()
    while todo:
        m = todo.pop(0)
        if m in seen:
            continue
        seen.add(m)
        if m != top and m in memdir:
            ls = sorted(memdir[m], key=lambda p: (not re.search(r"_tt|_TT|tc", p.name), p.name))
            libs.append(ls[0]); continue
        if m not in have:
            if m == top and topfile:
                f = Path(topfile)
            else:
                c = sorted(DEFS.get(m, []), key=lambda f: rank(m, f))
                if not c:
                    continue
                free = [f for f in c if not (set(bodies(f)) & set(have))]
                f = (free or c)[0]
            files.append(f)
            for d in bodies(f):
                have.setdefault(d, f)
        todo.extend(w for w in bodies(have[m]).get(m, ()) if (w in DEFS or w in memdir) and w not in seen)
    inc, k = [], 0
    texts = list(files)
    while k < len(texts):
        t = texts[k].read_text(errors="replace"); k += 1
        for n in INC.findall(t):
            for c in byname.get(Path(n).name, [])[:1]:
                if c not in inc: inc.append(c); texts.append(c)
        for n in PKGUSE.findall(t):
            if n in pkgs and pkgs[n] not in files:
                files.append(pkgs[n]); texts.append(pkgs[n])
    # packages first, then dependencies before users (reverse discovery order)
    pk = [f for f in files if f in pkgs.values()]
    OWN.clear(); OWN.update(have)
    return pk + [f for f in reversed(files) if f not in pk], inc, libs
# modules defined only outside <base>/rtl (generated core wrappers): every distinct definition is a candidate
MODRE = re.compile(r"^\s*module\s+(\w+)", re.M)
missing = {m for m, c in inv["cores"].items() if not c["param_wrap"] and m not in mod and (not only or m in only)}
cand = {}
if missing:
    for root, subs, names in os.walk(base):
        subs[:] = [x for x in subs if x not in (".git", "obj_dir", "build", "tb", "test")]
        for n in names:
            if not n.endswith((".sv", ".v")) or "6_final" in n or "mutant" in n or n.endswith("_bb.v") or n.startswith("tb_") or "synth" in n:
                continue
            f = os.path.join(root, n)
            try:
                if os.path.getsize(f) > 3_000_000: continue
                t = open(f, errors="replace").read()
            except OSError:
                continue
            for m in MODRE.findall(t):
                if m in missing:
                    cand.setdefault(m, {}).setdefault(hashlib.sha256(t.encode()).hexdigest(), (os.path.getmtime(f), f))
EXTRA = {}
for f in inv.get("extra_files", []):
    for m in MODRE.findall(Path(f).read_text(errors="replace")):
        EXTRA.setdefault(m, f)
made = []
for m, c in sorted(inv["cores"].items()):
    if only and m not in only: continue
    pw = c["param_wrap"][0] if c["param_wrap"] else None
    psets = []
    if pw:
        psets = [({}, c["parents"][:3])]
    else:
        for key, r in (eff.get(m) or {}).items():
            d = {k: v for k, v in json.loads(key).items() if v is not None and k not in LABELS}
            if d not in [x[0] for x in psets]: psets.append((d, r["types"]))
        if not psets: psets = [({}, [])]
    top = pw["base"] if pw else m
    if top in DEFS:
        candidates = [None]
    elif m in cand:
        candidates = [f for _, f in sorted(cand[m].values(), reverse=True)][:5]
    else:
        made.append(dict(die=inv["die"], module=m, kit=None, why="no RTL for %s in the die source tree" % top)); continue
    n = 0
    for ds, (pset, ptypes), wf in [(d, q, w) for d in c["define_sets"] for q in psets[:4] for w in candidates]:
            if wf is None:
                files, inc, libs = sources(top)
            else:
                for f in [Path(wf)] + sorted(Path(wf).parent.glob("*.sv")):
                    for d in bodies(f):
                        if f not in DEFS.setdefault(d, []) and (str(f) == wf or d != top):
                            DEFS[d].append(f)
                files, inc, libs = sources(top, wf)
            name = m if n == 0 else "%s__v%d" % (m, n)
            n += 1
            d = Path(out) / name
            (d / "rtl" / "inc").mkdir(parents=True, exist_ok=True); (d / "lib").mkdir(exist_ok=True)
            vf = []
            for i, f in enumerate(files):
                dst = d / "rtl" / ("%02d_%s" % (i, f.name)); vf.append("/work/rtl/" + dst.name)
                txt = f.read_text(errors="replace")
                dst.write_text(BODY2.sub(lambda b: b.group(0) if OWN.get(b.group(1), f) == f else "\n// duplicate module %s removed\n" % b.group(1), txt))
            for f in inc:
                shutil.copy(f, d / "rtl" / "inc" / f.name)
            if pw:
                (d / "rtl" / "zz_wrap.sv").write_text(PW.wrapper_sv(m, pw["base"], pw["params"])); vf.append("/work/rtl/zz_wrap.sv")
            lb = []
            for l in libs:
                shutil.copy(l, d / "lib" / l.name); lb.append("/work/lib/" + l.name)
            cfg = ["export DESIGN_NAME = " + m, "export SYNTH_HDL_FRONTEND = slang",
                   "export VERILOG_FILES = " + " ".join(vf), "export VERILOG_INCLUDE_DIRS = /work/rtl/inc /work/rtl",
                   "export VERILOG_DEFINES = " + " ".join("-D" + x for x in ds["defines"])]
            if pset: cfg.append("export VERILOG_TOP_PARAMS = " + " ".join("%s %s" % kv for kv in pset.items()))
            if lb: cfg.append("export ADDITIONAL_LIBS = " + " ".join(lb))
            (d / "config.mk").write_text("\n".join(cfg) + "\n")
            meta = dict(die=inv["die"], module=m, kit=str(d), defines=ds["defines"], params=pset, param_wrap=pw,
                        parent_types=ds["types"][:4], param_types=ptypes[:4], n_define_sets=len(c["define_sets"]), n_param_sets=len(psets),
                        reads=c["reads"], wrapper=wf, files=[str(f) for f in files], variant=n - 1)
            (d / "meta.json").write_text(json.dumps(meta, indent=1))
            made.append(meta)
json.dump(made, open(Path(out) / "kits.json", "w"), indent=1)
print("kits", sum(1 for x in made if x.get("kit")), "unbuildable", sum(1 for x in made if not x.get("kit")))
