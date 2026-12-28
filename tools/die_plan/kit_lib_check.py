#!/usr/bin/env python3
"""kit_lib_check.py KIT_DIR --type TYPE --libs KIT-LIBS-<plan>.tsv [--macros DIR]

Run on a finished kit before placement.  Reads every .lib named in KIT_DIR/config.mk and kit.env and in the files they include, whatever the
variable is called, and takes the sha256 of exactly the file the line names (/work/... is the kit folder).  Stops (exit 1) if a core library is not
the file the die plan names for that core in that type, or if a name or an include cannot be resolved.  The ASAP7 cell libraries (platform and
nomcap) and the ss libraries are not compared with anything: each such group gets a line "not checked: ...".
Exit 0 = all match, 1 = stop, 2 = the check could not run (never a pass).
KIT-LIBS-<plan>.tsv is written by plan_libs.py from the plan and its tree.  Reads only.
"""
import argparse, hashlib, os, re, sys
# named by a plan although wrong: reported, does not stop (COORD decides per case)
WRONG = {"71edf454ba66": "the plan's own library is from an older build: 451 outputs on the wrong clock edge",
         "ef2e9c12734b": "interim, NOT FOR SIGNING, replaced by the full library on 26 Dec", "52f7449227de": "interim, NOT FOR SIGNING, replaced by the full library on 26 Dec"}
# Named exception (COORD, 26 Dec 2026, asked for by S81-SLICE): the interim library of this one core with its clock delays corrected
# (hub S81-CORE-LIBS-1225/interim_capc5r_1bd42f9b082c/corrected_clock_path_1226).  Only this core, only these 16 types, each sha only for its corner,
# only where the plan still names the interim files below; TT and FF have to be swapped together.  Everything else stops as before.
EXC = {"core": "ot_s81sl_capc5r",
 "types": {"dsdv_slice_" + x for x in ("c1x_C__t1 c1x_C__t3 c1x_C__t4 c1x_C__t5 c1x_C__t6 c1x_C__t7 c1x_C__t8 c1x_C__t9 c1x_C__t10 c3x_C__t1 iq_C__t1 kv512_C__t1 "
           "lepe_mu_C__t1 lepe_nh_mus_C__t1 lepw_mu_C__t1 lepw_mus_C__t1").split()},
 "old": {"tt": "ef2e9c12734b5f2604b6faf43064a0f82565d42dd009f7918fce679c1f63ba4a", "ff": "52f7449227dec4cd95dfad250df68700fb4929062daf3a3050f3673eabde5374",
         "ss": "d4e995f04c5dc04e86c85a16b60a54eb246c265040adac42b06089466ce07af1"},
 "new": {"tt": "9d8f4cfb031bc1e0e51534692c823e352a2eed8b97e08f09f604c65c05de3c5e", "ff": "834d29f626fe951a47e95030ba92e5218554623e34991dff5696a8afa61a6d6b",
         "ss": "b1b6841187f7e31c59416a2047e890ff404e22744f4b5c22d3abcb7d12243c61"}}
def die(m): print("CANNOT CHECK:", m); sys.exit(2)
def sha(f):
    h = hashlib.sha256()
    with open(f, "rb") as x:
        for b in iter(lambda: x.read(1 << 22), b""): h.update(b)
    return h.hexdigest()
a = argparse.ArgumentParser(); a.add_argument("kit"); a.add_argument("--type", required=True); a.add_argument("--libs", required=True)
a.add_argument("--macros", help="folder of the library files (default KIT_DIR/macros)"); a = a.parse_args()
plan = {}; memory = {}; head = ""
if not os.path.isfile(a.libs): die("no library table " + a.libs)
for l in open(a.libs):
    if l.startswith("#"): head = l[1:].strip(); continue
    f = l.rstrip("\n").split("\t")
    if len(f) < 5 or f[0] == "type": continue
    if f[0] == a.type: plan.setdefault(f[1], []).append(f[2:5])
    if f[0] == "*memory*": memory.setdefault(f[1], {"tt": set(), "ff": set()}); memory[f[1]]["tt"].add(f[2]); memory[f[1]]["ff"].add(f[3])
if not plan: die(f"type {a.type} is not in {a.libs}")
cfg = [p for p in (os.path.join(a.kit, n) for n in ("config.mk", "kit.env")) if os.path.isfile(p)]
if not cfg: die("no config.mk or kit.env in " + a.kit)
bad = 0; notes = []; lines = []; var = {}; read = set()
def stop(*m):
    global bad
    print("STOP", *m); bad += 1
def expand(t):   # variables set in the kit's own files; anything else stays as it is written
    for _ in range(9):
        n = re.sub(r"\$[({](\w+)[)}]", lambda m: var.get(m[1], m[0]), t)
        if n == t: break
        t = n
    return t
def local(p):   # the file a path in the kit names, seen from outside the container
    if p == "/work" or p.startswith("/work/"):
        p = p[6:]
        return os.path.join(a.macros, p[7:]) if a.macros and p.startswith("macros/") else os.path.join(a.kit, p)
    return p if os.path.isabs(p) else os.path.join(a.kit, p)
def load(f):
    r = os.path.realpath(f)
    if r in read: return
    read.add(r)
    for l in open(f, errors="replace").read().replace("\\\n", " ").split("\n"):
        l = re.sub(r"(?<!\\)#.*", "", l)
        m = re.match(r"\s*(-?include|sinclude|source|\.)\s+(\S.*)", l)
        if m:
            for q in expand(m[2]).split():
                q = q.strip("'\"")
                if re.match(r"\$[({](PLATFORM_DIR|FLOW_HOME)[)}]/", q): notes.append(f"included file of the flow {q}"); continue
                if re.search(r"[$*?()]", q): stop("include cannot be resolved:", q, "in", f); continue
                if os.path.isfile(local(q)): load(local(q))
                elif m[1] in ("-include", "sinclude"): notes.append(f"optional include {q}, which does not exist")
                else: stop("included file not found:", q, "in", f)
            continue
        m = re.match(r"\s*(?:export\s+|override\s+)*(\w+)\s*[:+?]*=\s*(.*)", l)
        if m and not re.match(r"\s*(?:export\s+|override\s+)*\w+\s*\+=", l): var[m[1]] = m[2].strip().strip("'\"")
        if ".lib" in l: lines.append((m[1] if m else "(no variable)", m[2] if m else l, f))
for p in cfg: load(p)
CELLS = re.compile(r"(\$[({]PLATFORM_DIR[)}]|/OpenROAD-flow-scripts/flow/platforms/asap7)/lib/NLDM/asap7sc7p5t_\w+\.lib(\.gz)?|/work/nomcap/asap7sc7p5t_\w+\.lib(\.gz)?")
PATH = re.compile(r"(?:\$\(\w+\)|\$\{\w+\}|[^\s'\"$(),;=])+\.lib(?:\.gz)?(?![\w.*%])")
use = {}; cells = set()
for v, t, f in lines:
    rest = t
    for m in PATH.finditer(t):
        p = m[0]; rest = rest.replace(p, " ", 1)
        if CELLS.fullmatch(p): cells.add(p); continue
        p = expand(p)
        if CELLS.fullmatch(p): cells.add(p); continue
        if re.search(r"[$*?%\[\]]", p): stop("library path cannot be resolved:", p, "in", v); continue
        use.setdefault(os.path.normpath(p), set()).add(v)
    if ".lib" in rest: stop("library name cannot be read from the line:", v, "=", " ".join(rest.split())[:160])
if not use and not bad: die("no core library on any line of " + ", ".join(cfg))
if cells: notes.append(f"{len(cells)} ASAP7 cell library file(s) of the platform or nomcap folder")
for n in sorted(os.listdir(a.kit)):
    f = os.path.join(a.kit, n)
    if n.endswith((".tcl", ".sh", ".mk")) and os.path.isfile(f) and os.path.realpath(f) not in read:
        k = sum(".lib" in re.sub(r"^\s*#.*", "", l) for l in open(f, errors="replace"))
        if k: notes.append(f"script {n}: {k} line(s) name a .lib")
print("plan:", head); print("kit :", ", ".join(map(os.path.abspath, cfg))); seen = {}; exc = {}
LIST = re.compile(r"\w*(LIB_FILES|ADDITIONAL_LIBS|MACRO_LIBS)\w*")
for p in sorted(use):
    b = os.path.basename(p); m = re.match(r"(.+)_(tt|ff|ss)\.lib$", b); listed = any(LIST.fullmatch(v) for v in use[p])
    if not m: stop(p, "name does not say core and corner"); continue
    core, cor = m[1], m[2]
    if not listed: print("NOTE", p, "is named only in", ",".join(sorted(use[p])), "- checked, but it does not count as being on a library line")
    wrong = [v for v in use[p] if v[:3] in ("TC_", "BC_", "WC_") and dict(TC_="tt", BC_="ff", WC_="ss")[v[:3]] != cor]
    if wrong: print("NOTE", p, "is a", cor, "library on the line", ",".join(sorted(wrong)))
    if listed: seen.setdefault(core, set()).add(cor)
    f = local(p)
    if not os.path.isfile(f): stop(p, "file not found:", f); continue
    s = sha(f)
    if core not in plan and core not in memory:   # file name is not the core's name: take the core whose library the plan names with this sha
        q = [k for k, v in plan.items() if any(s in w[:2] for w in v)]
        if q:
            if listed: seen.setdefault(q[0], set()).add(cor)
            print("NOTE", b, "is the plan's library of", q[0]); core = q[0]
    if core not in plan and core in memory:
        if cor == "ss": notes.append(f"{b} {s[:12]}, ss library of a memory macro")
        elif s in memory[core][cor]: print("ok  ", b, s[:12], "memory macro, a", cor, "copy in the plan's tree")
        else: stop(b, "memory macro: kit has", s[:12], "which is none of the", cor, "copies in the plan's tree")
        continue
    if core not in plan: stop(b, s[:12], "the plan names no library for this core in", a.type); continue
    if core == EXC["core"] and a.type in EXC["types"] and s == EXC["new"][cor] and all(w[:2] == [EXC["old"]["tt"], EXC["old"]["ff"]] for w in plan[core]):
        exc.setdefault(cor, set()).add("new"); print("EXC ", b, s, "named exception: interim library with corrected clock delays instead of the plan's", EXC["old"][cor]); continue
    if core == EXC["core"] and cor != "ss": exc.setdefault(cor, set()).add("plan")
    if core == EXC["core"] and cor == "ss" and s != EXC["old"]["ss"]:
        print("STOP", b, "kit has", s[:12], "allowed for this core: the interim ss library", EXC["old"]["ss"][:12], "or, in the 16 named types, the corrected one"); bad += 1; continue
    if cor == "ss": notes.append(f"{b} {s[:12]}, ss library: the plan names only tt and ff"); continue
    want = [w[0 if cor == "tt" else 1] for w in plan[core]]
    if s in want:
        print("ok  ", b, s[:12])
        if s[:12] in WRONG: print("WARN", b, s[:12], WRONG[s[:12]])
    else: print("STOP", b, "kit has", s[:12], "plan names", ",".join(sorted({w[:12] for w in want})), plan[core][0][2]); bad += 1
if "new" in {x for c in ("tt", "ff") for x in exc.get(c, ())} | exc.get("ss", set()) and any(exc.get(c) != {"new"} for c in ("tt", "ff")):
    print("STOP", EXC["core"], "corrected and old libraries mixed:", "; ".join(f"{c} {'+'.join(sorted(exc.get(c, {'not listed'})))}" for c in ("tt", "ff", "ss") if c != "ss" or c in exc)); bad += 1
for core in sorted(plan):
    for cor in ("tt", "ff"):
        if all(w[0 if cor == "tt" else 1] in ("none", "missing") for w in plan[core]):
            print("NOTE", core, cor, "the plan's tree holds no such library"); continue
        if cor not in seen.get(core, ()): print("STOP", core, cor, "named by the plan, not on the kit's library lines"); bad += 1
for n in notes: print("not checked:", n)
print(f"RESULT {a.type}: " + (f"STOP, {bad} finding(s)" if bad else f"PASS, {len(use)} core library files read, {len(notes)} line(s) 'not checked' above" + (f", {len(exc)} of them by the named exception for {EXC['core']} (corners {', '.join(sorted(exc))})" if any("new" in v for v in exc.values()) else ""))); sys.exit(1 if bad else 0)
