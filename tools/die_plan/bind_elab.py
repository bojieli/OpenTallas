"""bind_elab: the as-built die, elaborated and flattened to its leaves (front end of tools/die_plan/bind.py).

The as-built die top (a GEN die.v or a hand-written die top) and the RTL below it are elaborated by Yosys:

  * the die top and every DISSOLVE module (`asbuilt.dissolve`: structural parents the plan splits across partitions,
    e.g. a CB16 cluster or a slice flat parent) are read in full;
  * every other module is a LEAF: read with `read_verilog -lib` (interface only) and black-boxed after `hierarchy`,
    so its RTL is instantiated unchanged by the generated partitions, with the parameters Yosys derived for it;
  * a master with no RTL at all (a die relay / landing / reset repeater of the GEN) stays an unknown cell; it must be
    removed by an `asbuilt.transport` rule (which also gives its port directions).

`flatten()` walks the Yosys JSON from the top through the dissolved modules and returns one `Flat` netlist: every
leaf / glue / unknown cell with its full instance path, module (original name), parameters and per-bit pin nets
(global net ids; constants as '0' '1' 'x' 'z').

    python3 tools/die_plan/bind.py elab PLAN.json --out DIR      (writes DIR/asbuilt.json, the Yosys netlist)
"""
import json
import os
import re
import shutil
import shlex
import subprocess
import tempfile
from pathlib import Path

# REPO-ROOT-1123 (COORD 17:25, FABLE flow review; S81 J9 B1 main-tools gate died after 2191 s reading a
# repository-relative dead-input proof under rt/<sha>/ instead of the gate tree): $OT_REPO_ROOT names the repository
# tree whose repository-relative DATA (dead-input proofs, sink bins, plan inputs, fallback RTL) a run reads, so a gate can
# run rt tools against its own tree.  Unset (or not a directory) -> the tool checkout, as before.
REPO = (Path(os.environ["OT_REPO_ROOT"]).resolve() if os.path.isdir(os.environ.get("OT_REPO_ROOT") or "")
        else Path(__file__).resolve().parents[2])
SKIP_DIR = re.compile(r"/(test|tests|tb|bench)/|/tb_[^/]*$|_tb\.s?v$")
# Automatic recursive production discovery must not consume tool output pools.
# Explicit file arguments or a root naming such a pool remain intentional inputs.
AUTO_OUTPUT_DIRS = frozenset({"build", "obj_dir", ".cache", "coverage_probe", "merged_annotated"})
MOD_RE = re.compile(r"^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+([A-Za-z_][A-Za-z0-9_$]*)", re.M)
INST_RE = re.compile(r"(?<![.\w$`])([A-Za-z_][A-Za-z0-9_$]*)(?![A-Za-z0-9_$])(?=\s*(?:#\s*\(|[A-Za-z_\\`]))")  # filtered by the index
YOSYS_IMAGE = os.environ.get("OT_BIND_YOSYS_IMAGE", "openroad/orfs:asap7lock")
# NATIVE-YOSYS-DEFAULT 11-29 (COORD native yosys decision; A/B kv / qc / s81 x3 types each on epyc7: elab json and emitted RTL byte-identical
# to docker 0.67 16470cea1d34): with OT_BIND_YOSYS unset the bind runs the ONE qualified native Yosys 0.68 (git 38e001a6f) whose bytes hash to
# QUALIFIED_YOSYS_SHA256; any other / missing binary -> docker.  Fallback knobs: OT_BIND_YOSYS=docker (this run) or
# OT_BIND_YOSYS_DEFAULT=docker (env or host profile).  OT_BIND_YOSYS=<path> keeps its old meaning (explicit pin).
QUALIFIED_YOSYS_SHA256 = "db403febed0daa473f15daa3bcc0f8eab7fcf5c242f79be070d656ba173d6373"
QUALIFIED_YOSYS_PATHS = ("~/.local/opentallas-tools/yosys-0.68-db403feb/bin/yosys", "~/.local/opentallas-tools/yosys-0.68/bin/yosys")
_QUALIFIED = {}


def _sha256(f):
    """hex sha256 of an open binary file, in chunks (hashlib.file_digest needs Python 3.11)"""
    import hashlib
    h = hashlib.sha256()
    for part in iter(lambda: f.read(1 << 20), b""):
        h.update(part)
    return h.hexdigest()


def qualified_native_yosys(paths=QUALIFIED_YOSYS_PATHS, want=QUALIFIED_YOSYS_SHA256):
    """the first existing binary of PATHS whose sha256 is WANT (memoized per path / size / mtime), else None"""
    for p in paths:
        p = os.path.expanduser(p)
        try:
            st = os.stat(p)
        except OSError:
            continue
        key = (p, st.st_size, st.st_mtime_ns, want)
        if key not in _QUALIFIED:
            try:
                with open(p, "rb") as f:
                    _QUALIFIED[key] = _sha256(f) == want and os.access(p, os.X_OK)
            except OSError:
                _QUALIFIED[key] = False
        if _QUALIFIED[key]:
            return p
    return None


def bind_yosys():
    """the Yosys executable of a bind elab, or None = the ORFS image in docker"""
    v = os.environ.get("OT_BIND_YOSYS", "").strip()
    if v.lower() == "docker":
        return None
    if v:
        return v
    if os.environ.get("OT_BIND_YOSYS_DEFAULT", "native").strip().lower() == "docker":
        return None
    return qualified_native_yosys()
YOSYS_IN_IMAGE = "/OpenROAD-flow-scripts/tools/install/yosys/bin/yosys"


class ElabError(Exception):
    pass


def _strip(text):
    text = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group(0)), text, flags=re.S)
    return re.sub(r"//[^\n]*", "", text)


def module_index(roots, files, base):
    """{module: [file, ...]} over the RTL roots (recursively, test benches skipped) and the extra files."""
    idx = {}
    paths = []
    for r in roots:
        rp = Path(r) if Path(r).is_absolute() else Path(base) / r
        if rp.is_file():
            paths.append(rp)
            continue
        discovered = []
        for directory, subdirs, names in os.walk(rp):
            subdirs[:] = [d for d in subdirs if d not in AUTO_OUTPUT_DIRS]
            for name in names:
                p = Path(directory) / name
                if p.suffix in (".sv", ".v") and not SKIP_DIR.search(str(p)):
                    discovered.append(p)
        # Preserve the original deterministic lexical duplicate ordering while
        # pruning tool outputs before even enumerating their generated files.
        paths += sorted(discovered)
    paths += [Path(f) if Path(f).is_absolute() else Path(base) / f for f in files]
    import rtl_scan
    for p in paths:
        try:
            names = rtl_scan.scan("bind_elab.module_names", p, _module_names)   # BIND-SPEED-1124 #2: one scan per file
        except OSError:
            continue
        for n in names:
            idx.setdefault(n, [])
            if str(p) not in idx[n]:
                idx[n].append(str(p))
    return idx


def _module_names(t):
    """the module names one file defines, in text order (module_index)"""
    if "module" not in t:
        return []
    return [m.group(1) for m in MOD_RE.finditer(_strip(t))]


_BODY_TEXT = {}             # BIND-SPEED-1124: path -> (stat key, comment-stripped text, {name: body}, names declared in the file)
# GATE-SPEEDUP 11-30: pick() asks every preferred file for every module name; a name the file does not declare used to cost a full-text
# search each (kit-rtl of one S81 type: 92 of 265 s).  The declarations are read once per file; the same prefix as the body search.
_DECL_RE = re.compile(r"^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+([A-Za-z_]\w*)\b", re.M)
_PLAIN_NAME = re.compile(r"[A-Za-z_]\w*")
_BODY_BYTES = [0]
BODY_CACHE_MAX = 4 << 30    # characters of stripped text kept; past it the oldest files are dropped (re-read on the next call)


def module_body(path, name):
    """the body of module `name` in file `path` (comments stripped); memoized per file on its stat (dev, inode, size, mtime_ns,
    ctime_ns) -- S81 C10 bind: 235 s of analyse re-read and re-stripped the same files for every call"""
    p = str(path)
    st = os.stat(p)
    sk = (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)
    hit = _BODY_TEXT.get(p)
    if hit is None or hit[0] != sk:
        if hit is not None:
            _BODY_BYTES[0] -= len(hit[1])
        text = _strip(Path(p).read_text(errors="replace"))
        hit = (sk, text, {}, frozenset(_DECL_RE.findall(text)))
        _BODY_TEXT[p] = hit
        _BODY_BYTES[0] += len(hit[1])
        while _BODY_BYTES[0] > BODY_CACHE_MAX and len(_BODY_TEXT) > 1:
            old = next(iter(_BODY_TEXT))
            _BODY_BYTES[0] -= len(_BODY_TEXT.pop(old)[1])
    bodies = hit[2]
    if name not in bodies and _PLAIN_NAME.fullmatch(name) and name not in hit[3]:
        bodies[name] = ""
    if name not in bodies:
        m = re.search(r"^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+" + re.escape(name) + r"\b(.*?)\bendmodule\b", hit[1], re.S | re.M)
        bodies[name] = m.group(1) if m else ""
    return bodies[name]


def instantiated(body, idx):
    return {m.group(1) for m in INST_RE.finditer(body) if m.group(1) in idx}


def validate_preferred_files(prefer):
    """An explicitly preferred HDL file must exist; missing optional search directories keep their old semantics.

    Otherwise a sparse checkout can silently select another same-named module with a different hardware ABI.
    """
    missing = [str(p) for p in prefer if Path(p).suffix.lower() in (".v", ".sv", ".vh", ".svh")
               and not Path(p).is_file()]
    if missing:
        raise ElabError("preferred HDL source missing: " + ", ".join(missing)
                        + "; restore the source checkout or correct the explicit preference")


def closure(names, idx, prefer):
    """every file needed to elaborate `names` fully (their own definitions and everything below them)."""
    validate_preferred_files(prefer)
    seen, files, missing = set(), [], set()
    todo = list(names)
    while todo:
        n = todo.pop()
        if n in seen:
            continue
        seen.add(n)
        f, _ = pick(idx, n, prefer)
        if f is None:
            missing.add(n)
            continue
        if f not in files:
            files.append(f)
            # a tool reads the whole file: every module defined in it needs its children too
            for m in MOD_RE.finditer(_strip(Path(f).read_text(errors="replace"))):
                todo += sorted(instantiated(module_body(f, m.group(1)), idx))
        todo += sorted(instantiated(module_body(f, n), idx))
    return files, sorted(missing)


def pick(idx, name, prefer):
    """the one file whose definition of `name` is used: a `prefer` file wins (the later entry), else the only one;
    several candidates with no preference -> the first path that is not a black box (_bb.v), recorded as ambiguous."""
    c = list(idx.get(name, []))
    # A preferred concrete file is an explicit source, even when its parent is
    # intentionally excluded from automatic production discovery. It must really
    # define this module; arbitrary same-named generated duplicates never win.
    existing = {Path(f).resolve() for f in c}
    for p in prefer:
        p = Path(p)
        if p.is_file() and p.resolve() not in existing and module_body(p, name):
            c.append(str(p)); existing.add(p.resolve())
    if not c:
        return None, False
    pr = [f for f in c if any(Path(f).resolve() == Path(p).resolve() for p in prefer)]
    if pr:
        return max(pr, key=lambda f: max(i for i, p in enumerate(prefer) if Path(p).resolve() == Path(f).resolve())), False
    # preferred directories (e.g. the hard-macro libraries, in die_port_bind MACRO_DIRS order): behavioural model first
    dirs = [str(Path(p).resolve()) + "/" for p in prefer if Path(p).is_dir()]
    for d in dirs:
        ind = [f for f in c if str(Path(f).resolve()).startswith(d)]
        if ind:
            nb = [f for f in ind if not f.endswith("_bb.v")] or ind
            return nb[0], False
    nb = [f for f in c if not f.endswith("_bb.v")] or c
    return nb[0], len(set(nb)) > 1


LOGIC_RE = re.compile(r"\b(always(?:_ff|_comb|_latch)?|assign|initial)\b|\b(and|or|nand|nor|xor|xnor|not|buf|bufif[01]|notif[01])\s*\(")


def release_full_check(ab, base, idx, prefer):
    """opt-in (manifest `release_full`: [die master, ...]; DIE-HBM-10 10-28, owner rule "no stubs"): every module the
    bound netlist reaches under a release master, after `alias`, must resolve to a full RTL body.  Fails closed (ElabError)
    on an undefined module, a `_bb.v` black box, or a STUB (a module whose selected body has no always / assign / initial /
    gate primitive and instantiates nothing).  `release_full_allow` (regex list) names hard macros whose black box is the
    release view.  Returns the full-RTL manifest {master: {module, modules: {module: repo-relative file}}}."""
    masters = ab.get("release_full", [])
    if not masters:
        return None
    alias = ab.get("alias", {})
    allow = [re.compile(r) for r in ab.get("release_full_allow", [])]
    root = Path(base).resolve()

    def rel(f):
        fp = Path(f).resolve()
        try:
            return str(fp.relative_to(root))
        except ValueError:
            return str(fp)
    man, errs = {}, []
    for m in masters:
        top = alias.get(m, m)
        seen, todo, files = set(), [top], {}
        while todo:
            n = todo.pop()
            if n in seen:
                continue
            seen.add(n)
            if any(r.search(n) for r in allow):
                continue
            f, _ = pick(idx, n, prefer)
            if f is None:
                errs.append(f"{m}: {n} undefined")
                continue
            files[n] = rel(f)
            if f.endswith("_bb.v"):
                errs.append(f"{m}: {n} selects the black box {rel(f)}")
                continue
            body = module_body(f, n)
            ch = instantiated(body, idx) - {n}
            if not ch and not LOGIC_RE.search(body):
                errs.append(f"{m}: {n} selects a STUB body in {rel(f)} (no logic, no instances)")
            todo += sorted(ch)
        man[m] = dict(module=top, modules=dict(sorted(files.items())))
    if errs:
        raise ElabError("release_full (no stubs): " + "; ".join(errs))
    return man


def make_shim(orig_file, orig, rule, repl_file):
    """a generated module named `orig` (its own header, parameters accepted) that instantiates the substitute module:
    asbuilt.substitute {orig: {"module": M, "ports": {orig_port: [M ports...]}, "params": {...}, "reason": ...}}.
    Ports not named map to the same name; substitute inputs left unconnected are reported UNDRIVEN by bind."""
    sys_path = str(Path(__file__).resolve().parents[1])
    import sys as _s
    if sys_path not in _s.path:
        _s.path.insert(0, sys_path)
    import die_port_bind as D
    rule = {"module": rule} if isinstance(rule, str) else rule
    om = next(m for m in D.parse_modules(Path(orig_file).read_text(errors="replace"), orig_file) if m.name == orig)
    rm = next(m for m in D.parse_modules(Path(repl_file).read_text(errors="replace"), repl_file) if m.name == rule["module"])
    pdecl = ", ".join(f"parameter {k} = {v}" for k, v in om.params.items()
                      if re.search(r"\bparameter\b[^;]*\b" + re.escape(k) + r"\b", Path(orig_file).read_text(errors="replace")))
    ports = []
    for pn in om.order:
        d, rng = om.ports[pn]
        r = "".join(f"[{a}:{b}]" for a, b in rng)
        ports.append(f"    {d} wire {r} {pn}")
    pm = rule.get("ports", {})
    conns, assigns = {}, []
    for pn in om.order:
        d = om.ports[pn][0]
        for q in pm.get(pn, [pn]):
            if q not in rm.ports:
                continue
            if d == "input":
                conns[q] = pn
            elif q not in conns:
                conns[q] = f"s_{q}"
                assigns.append((pn, q))
            else:
                assigns.append((pn, q))
            if d != "input":
                break
    missing_in = [q for q in rm.order if q not in conns and rm.ports[q][0] == "input"]
    missing_out = [q for q in rm.order if q not in conns and rm.ports[q][0] == "output"]
    unmapped = [pn for pn in om.order if not any(q in rm.ports for q in pm.get(pn, [pn]))]
    rp = ", ".join(f".{k}({v})" for k, v in rule.get("params", {}).items())
    wdecl = "".join(f"    wire {''.join(f'[{a}:{b}]' for a, b in rm.ports[q][1])} s_{q};\n" for _, q in assigns
                    if conns.get(q) == f"s_{q}" and not any(x == q for x in [y for _, y in assigns][:0]))
    wdecl = "".join(sorted(set(wdecl.splitlines(True))))
    cs = ",\n".join(f"        .{q}({conns[q]})" if q in conns else f"        .{q}()" for q in rm.order)
    asg = "".join(f"    assign {pn} = s_{q};\n" for pn, q in assigns)
    txt = (f"// GENERATED by tools/die_plan/bind_elab.py: as-built substitution {orig} -> {rule['module']} "
           f"({rule.get('reason', 'no reason given')}).  Do not edit.\n"
           f"module {orig} " + (f"#({pdecl}) " if pdecl else "") + "(\n" + ",\n".join(ports) + "\n);\n" + wdecl +
           f"    {rule['module']}" + (f" #({rp})" if rp else "") + f" u_sub (\n{cs}\n    );\n" + asg + "endmodule\n")
    return txt, dict(orig=orig, module=rule["module"], unconnected_inputs=missing_in, open_outputs=missing_out,
                     orig_ports_unmapped=unmapped, reason=rule.get("reason"))


def plan_sources(ab, base, idx=None, shim_dir=None):
    """resolve the as-built source set: (top files, full files, lib files, record).  Full = the die top(s) and every
    dissolve module's file; lib = one file per leaf module referenced by them (interface only)."""
    roots = ab.get("rtl_roots", ["rtl"])
    files = list(ab.get("files", []))
    tops = [str(Path(base) / f) if not Path(f).is_absolute() else f for f in ab["netlist"]]
    prefer = [str(Path(base) / f) if not Path(f).is_absolute() else f for f in ab.get("prefer", [])]
    validate_preferred_files(prefer)
    if idx is None:
        idx = module_index(roots, files, base)
    subst = ab.get("substitute", {})
    pvar = [r["module"] for r in ab.get("substitute_parent", [])]
    dissolve = set(ab.get("dissolve", [])) | set(pvar)
    full, lib, amb, missing = [], [], {}, set()
    seen = set()
    todo = list(pvar)               # per-instance variants of dissolved parents are elaborated too
    for t in tops:
        body = _strip(Path(t).read_text(errors="replace"))
        todo += sorted(instantiated(body, idx))
        # die masters that are not defined anywhere (relays of a GEN die.v) stay unknown cells
        for m in re.finditer(r"^\s+([A-Za-z_][A-Za-z0-9_$]*)\s+(?:#\s*\(.*?\)\s*)?[A-Za-z_\\]\S*\s*\(", body, re.M):
            if m.group(1) not in idx and m.group(1) not in ("module", "input", "output", "wire", "assign"):
                missing.add(m.group(1))
    shims = []
    while todo:
        n = todo.pop()
        if n in seen:
            continue
        seen.add(n)
        if n in subst and shim_dir is not None:
            r = subst[n]
            rn = r if isinstance(r, str) else r["module"]
            of, _ = pick(idx, n, prefer)
            rf, _ = pick(idx, rn, prefer)
            if of is None or rf is None:
                raise ElabError(f"substitute {n} -> {rn}: definition missing")
            txt, rec = make_shim(of, n, r, rf)
            sf = Path(shim_dir) / f"shim_{n}.sv"
            sf.write_text(txt)
            full.append(str(sf))
            shims.append(rec)
            todo.append(rn)
            continue
        f, a = pick(idx, n, prefer)
        if f is None:
            missing.add(n)
            continue
        if a:
            amb[n] = idx[n]
        if n in dissolve:
            if f not in full:
                full.append(f)
            body = module_body(f, n)
            ch = instantiated(body, idx)
            todo += sorted(ch)
        else:
            if f not in lib:
                lib.append(f)
    lib = [f for f in lib if f not in full]
    rec = dict(modules=len(seen), full_files=len(full), lib_files=len(lib), ambiguous={k: v for k, v in sorted(amb.items())},
               undefined=sorted(missing), substituted=shims)
    return tops, full, lib, rec


def load_hard_params(files, base=None):
    """merge the frame-kit hard_params sidecars (tools/s81_dv/hard_params.py): {master: {param: value}}.  Fail closed on
    a master recorded with two different hardened sets (one hard view cannot hold both).
    Relative sidecars use the supplied source base, just like netlist/files; absolute paths stay absolute."""
    merged, src = {}, {}
    for f in files or []:
        path = Path(f)
        if base is not None and not path.is_absolute():
            path = Path(base) / path
        rec = json.loads(path.read_text())
        if rec.get("schema") != "opentallas.frame_kit.hard_params.v1":
            raise ElabError(f"hard_params: {f}: unknown schema {rec.get('schema')!r}")
        for m, ps in rec["masters"].items():
            if m in merged and merged[m] != ps:
                diff = {k: (merged[m].get(k), ps.get(k)) for k in sorted(set(merged[m]) | set(ps))
                        if merged[m].get(k) != ps.get(k)}
                raise ElabError(f"hard_params: {m}: {src[m]} and {f} record different hardened sets {diff}")
            merged[m], src[m] = dict(ps), src.get(m, f)
    return merged


def _bake(hdr, decl, mod, params):
    """hardened parameter values -> the stub's parameter defaults (header #() block or body parameter statements);
    every recorded parameter must be declared exactly once, else fail closed"""
    j = hdr.find("#")
    k = hdr.find("(", j) if j >= 0 else -1
    blk = (k, _match(hdr, k)) if j >= 0 and k >= 0 and not hdr[j + 1:k].strip() else None
    for p, v in params.items():
        rx = re.compile(rf"(?<![.\w$])({re.escape(p)}\s*=(?!=)\s*)")
        hits = []
        if blk:
            hits += [("hdr", m) for m in rx.finditer(hdr, blk[0], blk[1])]
        for i, d in enumerate(decl):
            if d.lstrip().startswith("parameter"):
                hits += [(i, m) for m in rx.finditer(d)]
        if len(hits) != 1:
            raise ElabError(f"hard_params: {mod}: parameter {p} declared {len(hits)} times in the stub (need 1) -- "
                            "the hardened set does not match this RTL")
        where, m = hits[0]
        s = hdr if where == "hdr" else decl[where]
        e, d = m.end(), 0
        while e < len(s):
            c = s[e]
            if c in "({[":
                d += 1
            elif c in ")}]":
                if d == 0:
                    break
                d -= 1
            elif c in ",;" and d == 0:
                break
            e += 1
        s = s[:m.end()] + str(v) + s[e:]
        if where == "hdr":
            if blk:
                blk = (blk[0], _match(s, blk[0]))
            hdr = s
        else:
            decl[where] = s
    return hdr, decl


def lib_stubs(lib, out_path, hard_params=None):
    """interface-only copies of the leaf (lib) files: each module's header (parameters + port list) and, for a
    non-ANSI header, its parameter / port declarations, then endmodule.  Yosys then never parses leaf bodies (some
    leaf RTL elaborates only under the tool of record, e.g. hierarchical references into generate blocks); the
    leaves stay black boxes either way, and the Verilator lint reads the real files.

    hard_params ({master: {param: value}}, PATH-S81/F2 10-25): a hard master whose frame kit stripped its #() overrides
    gets the hardened values as its stub defaults, so the black box has the interface of the hard VIEW (e.g. the NB=2
    q element), not of the RTL defaults.  Fail closed if a recorded master has no stub here."""
    out = []
    hard_params = dict(hard_params or {})
    baked = set()
    for f in lib:
        t = _strip(Path(f).read_text(errors="replace"))
        out.append(f"// ---- interface of {f}")
        out += [ln for ln in re.findall(r"^[ \t]*`(?:define|undef|include)\b(?:[^\n]*\\\n)*[^\n]*", t, re.M)]
        for m in MOD_RE.finditer(t):
            i = m.end()
            # skip a parameter block #( ... )
            j = i
            while j < len(t) and t[j].isspace():
                j += 1
            if j < len(t) and t[j] == "#":
                k = t.index("(", j)
                j = _match(t, k) + 1
            k = t.find("(", j)
            semi = t.find(";", j)
            if k < 0 or (0 <= semi < k):
                hdr_end = semi
            else:
                hdr_end = t.find(";", _match(t, k))
            hdr = t[m.start():hdr_end + 1]
            body_end = t.find("endmodule", hdr_end)
            body = t[hdr_end + 1:body_end]
            ansi = re.search(r"\b(input|output|inout)\b", hdr) is not None
            decl, lp = [], []
            # KV-PLAN-2 11-10 (KV-HOST-WI parent.sv, yosys write_verilog form): in a non-ANSI module, function/task
            # arguments are not module ports, and a generate block before the first port declaration (a parameter
            # guard) hid that declaration from the ";"-anchored scan.  Port declarations cannot sit in any of these
            # blocks, so scan the body with them blanked.
            body_decl = re.sub(r"\bfunction\b.*?\bendfunction\b|\btask\b.*?\bendtask\b|\bgenerate\b.*?\bendgenerate\b",
                               ";", body, flags=re.S)
            # Yosys write_verilog annotates non-ANSI ports with (* src = ... *).
            # Attributes are not declarations; blank them before the semicolon-anchored scan.
            body_decl = re.sub(r"\(\*.*?\*\)", " ", body_decl, flags=re.S)
            for st in re.finditer(r"(?:^|(?<=;))\s*((?:parameter|localparam|input|output|inout)\b[^;]*;)", body_decl):
                txt = st.group(1)
                if txt.startswith("localparam"):
                    lp.append(txt)
                elif not ansi or txt.startswith("parameter"):
                    decl.append(txt)
            # localparams / constant functions only when the interface needs them (a body localparam may sit in a
            # generate block and name a genvar)
            fall = {m2.group(1): m2.group(0) for m2 in
                    re.finditer(r"\bfunction\b(?:\s+automatic)?(?:\s+\w+)?(?:\s*\[[^\]]*\])?\s+(\w+).*?\bendfunction\b",
                                body, re.S)}
            need_txt = hdr + " ".join(decl)
            keep_lp, keep_fn = [], []
            changed = True
            while changed:
                changed = False
                for x in lp:
                    nm = re.match(r"localparam\b[^=]*?(\w+)\s*=", x)
                    if x not in keep_lp and nm and re.search(rf"\b{nm.group(1)}\b", need_txt):
                        keep_lp.append(x)
                        need_txt += " " + x
                        changed = True
                for nm, x in fall.items():
                    if x not in keep_fn and re.search(rf"\b{nm}\s*\(", need_txt):
                        keep_fn.append(x)
                        need_txt += " " + x
                        changed = True
            keep_lp.sort(key=lp.index)
            if hard_params.get(m.group(1)):
                # baked before the localparam selection so width localparams see the hardened values unchanged
                hdr, decl = _bake(hdr, decl, m.group(1), hard_params[m.group(1)])
                baked.add(m.group(1))
                out.append(f"// hardened parameter set baked from the frame kit hard_params sidecar: "
                           + ", ".join(f"{k}={v}" for k, v in hard_params[m.group(1)].items()))
            decl = ["    " + x for x in keep_lp + decl]
            fns = keep_fn
            out.append(hdr + "\n" + "\n".join(fns + decl) + "\nendmodule")
    missing = sorted(m for m, ps in hard_params.items() if ps and m not in baked)
    if missing:
        raise ElabError(f"hard_params: hardened masters with no leaf (lib) stub to bake: {missing} -- a full-body or "
                        "missing source would elaborate them with RTL defaults")
    Path(out_path).write_text("\n".join(out) + "\n")
    return str(out_path)


def _match(t, k):
    d = 0
    for i in range(k, len(t)):
        if t[i] == "(":
            d += 1
        elif t[i] == ")":
            d -= 1
            if d == 0:
                return i
    raise ElabError("unbalanced parentheses")


def validate_selected_parameters(tops, full, lib, defines=()):
    """Reject overrides absent from the actual selected master before opaque elaboration.

    Slang blackboxed modules can silently discard unknown overrides. Inspect the
    same selected source order given to the frontend, including aliased tops and
    staged interfaces, rather than finding another definition that happens to
    declare the requested parameter. Values remain the frontend's responsibility.
    """
    import sys
    tool_path = str(Path(__file__).resolve().parents[1])
    if tool_path not in sys.path:
        sys.path.insert(0, tool_path)
    import die_port_bind as D
    macro = dict(d.split("=", 1) if "=" in d else (d, "1") for d in defines)
    selected, sources = {}, {}
    for f in dict.fromkeys(list(lib) + list(full) + list(tops)):
        text = D.preprocess(_strip(Path(f).read_text()), dict(macro))
        sources[str(f)] = text
        for mod in D.parse_modules(text, str(f)):
            selected[mod.name] = mod
    rows, errors = [], []
    ident = r"[A-Za-z_][A-Za-z0-9_$]*"
    instance_pattern = re.compile(r"\s*(\\\S+|" + ident + r")(?:\s*\[[^\]]+\])*\s*\(")
    for f in dict.fromkeys(list(full) + list(tops)):
        text = sources[str(f)]
        # One lexical mask per selected file. Re-masking a multi-MB die for
        # every #(...) instance made this gate quadratic before Yosys started.
        masked = None
        for match in re.finditer(r"\b(" + ident + r")\s*#\s*\(", text):
            master = match.group(1)
            mod = selected.get(master)
            if mod is None:
                continue   # Undefined transport cells retain their existing gate.
            start = text.index("(", match.start())
            if masked is None:
                masked = D._lexical_mask(text, strings=True)
            end = D._closing_paren_masked(masked, start)
            instance = instance_pattern.match(text, end+1)
            if instance is None:
                continue   # The module's own parameter header, not an instance.
            params = D._split_commas(text[start+1:end])
            if len(params) == 1 and not params[0].strip():
                continue
            known = set(mod.params) - set(getattr(mod, "localparams", ()))
            requested = []
            for value in params:
                named = re.match(r"\s*\.\s*(" + ident + r")\s*\(", value)
                if named:
                    requested.append(named.group(1))
            if requested:
                missing = sorted(set(requested) - known)
            else:
                missing = [f"positional[{i}]" for i in range(len(known), len(params))]
            record = dict(master=master, instance=instance.group(1), source=f,
                          selected_source=mod.path, requested=requested or [f"positional[{i}]" for i in range(len(params))],
                          declared=sorted(known))
            rows.append(record)
            if missing:
                errors.append(f"{master} {instance.group(1)}: parameter(s) {', '.join(missing)} not declared by "
                              f"selected master {mod.path} (instance source {f})")
    if errors:
        raise ElabError("selected parameter overrides: " + "; ".join(errors))
    return rows


def yosys_script(ab, tops, full, lib, out_json, check=False, inc_files=()):
    dflags = " ".join(f"-D{d}" for d in ab.get("defines", []))
    incs = sorted({str(Path(f).parent) for f in list(tops) + list(full) + list(lib) + list(inc_files)})
    iflags = " ".join(f"-I{d}" for d in incs)
    lines = []
    if ab.get("frontend", "native") == "slang":
        # One compilation unit preserves cross-file parameterisation; interface
        # stubs are explicit empty blackboxes, structural parents retain names.
        body_modules = ({ab['top'], ab.get('_elab_top', ab['top'])} | set(ab.get('dissolve', []))
                        | set(ab.get('substitute', {})) | {r['module'] for r in ab.get('substitute_parent', [])})
        all_modules = set()
        for name in lib + full + tops:
            all_modules.update(m.group(1) for m in MOD_RE.finditer(_strip(Path(name).read_text())))
        # A full source file can co-host structural wrappers and physical hard
        # cores. Blackbox leaves BEFORE elaboration, including those co-hosts.
        # Named parameterized interfaces must be specialized before late blackboxing.
        abi_leaves = set(ab.get("slang_parameterized_blackboxes", []))
        bb = " ".join("--blackboxed-module " + n for n in sorted(all_modules - body_modules - abi_leaves))
        lines.append(f"read_slang --keep-hierarchy --empty-blackboxes --allow-use-before-declare --top {ab.get('_elab_top', ab['top'])} "
                     f"{bb} {dflags} {iflags} " + " ".join(lib + full + tops))
        # sv-elab specialises structural masters as master$top.instance.
        # Restore the same source-master metadata native paramod uses, before
        # selection/blackboxing and the flat-netlist instance identity proof.
        for name in sorted(all_modules):
            lines.append(f'setattr -mod -set hdlname "{name}" ={name} ={name}$*')
    elif ab.get("frontend", "native") == "native":
        for f in lib:
            lines.append(f"read_verilog -sv -lib -overwrite {dflags} {iflags} {f}")
        for f in full + tops:
            lines.append(f"read_verilog -sv -overwrite {dflags} {iflags} {f}")
    else:
        raise ElabError(f"unknown asbuilt.frontend {ab['frontend']}")
    subst = ab.get("substitute", {})
    pvar = sorted({r["module"] for r in ab.get("substitute_parent", [])})
    top = ab.get("_elab_top", ab["top"])
    keep = sorted({ab["top"], top} | set(ab.get("dissolve", [])) | set(subst) | set(pvar))
    sel = " ".join(f"={m} =A:hdlname={m}" for m in keep)
    lines += [f"hierarchy {'-check ' if check else ''}-top {top}",
              f"select -set keep {sel}",
              "blackbox =* @keep %d",
              "proc"]
    if ab.get("collect_memories"):
        if ab["collect_memories"] is not True:
            raise ElabError("asbuilt.collect_memories must be true when enabled")
        lines.append("memory_collect")
    lines.append(f"write_json {out_json}")
    return "\n".join(x for x in lines if x) + "\n"


def _docker_yosys(mounts, workdir, mem_gb):
    if not shutil.which("docker"):
        raise ElabError("no yosys: set OT_BIND_YOSYS or install docker with the ORFS image")
    args = ["docker", "run", "--rm", f"--memory={mem_gb}g", f"--memory-swap={mem_gb}g",
            "-u", f"{os.getuid()}:{os.getgid()}"]
    for mount in sorted({str(Path(x).resolve()) for x in mounts}):
        args.extend(("-v", f"{mount}:{mount}"))
    return args + ["-w", str(workdir)]


def yosys_image_id():
    """Resolve the configured container image once before emit workers fork."""
    try:
        result = subprocess.run(["docker", "image", "inspect", "--format", "{{.Id}}", YOSYS_IMAGE],
                                capture_output=True, text=True, timeout=15)
    except (OSError, subprocess.TimeoutExpired):
        return None
    image = result.stdout.strip()
    return image if result.returncode == 0 and re.fullmatch(r"sha256:[0-9a-f]{64}", image) else None


def run_yosys_batch(jobs, mounts, image, mem_gb=2):
    """Run each helper in its own Yosys process with one pinned container startup."""
    workdir = Path(jobs[0][0]).parent
    cmd = _docker_yosys(mounts, workdir, mem_gb)
    with tempfile.NamedTemporaryFile(mode="w", suffix=".sh", dir=workdir) as launcher:
        launcher.write("set -e\n")
        for script, log in jobs:
            launcher.write(shlex.join([YOSYS_IN_IMAGE, "-q", "-l", str(log), "-s", str(script)]) + "\n")
        launcher.flush()
        launcher_path = launcher.name
        # The container runs as this user. The explicit shell keeps each Yosys invocation isolated.
        result = subprocess.run(cmd + ["--entrypoint", "/bin/sh", image, launcher_path],
                                capture_output=True, text=True)
    if result.returncode:
        failed_log = next((p for _, p in reversed(jobs) if p.is_file()), None)
        detail = failed_log.read_text(errors="replace")[-3000:] if failed_log else ""
        raise ElabError(f"yosys native glue batch failed (rc {result.returncode}):\n"
                        f"{(result.stderr or '')[-3000:]}{detail}")


def run_yosys(script_path, log_path, mounts, mem_gb=32):
    """Yosys >= 0.40: bind_yosys() ($OT_BIND_YOSYS pin, else the qualified native build), else the ORFS image in docker (memory capped, no swap)."""
    exe, cwd = bind_yosys(), None
    if exe:
        # slang writes src attributes relative to its cwd, and every src-derived name (asbuilt.glue_source_names $src_
        # digests = plan relay_sites keys) assumes cwd = the script dir, as the docker workdir below is.  A native run
        # that inherited the caller's cwd renamed those registers (S81 12-01: 66 column types SEAT-MISS).
        cwd = Path(script_path).resolve().parent
        exe = str(Path(exe).resolve()) if os.sep in exe else exe
        cmd = [exe, "-q", "-l", str(Path(log_path).resolve()), "-s", str(Path(script_path).resolve())]
    else:
        cmd = _docker_yosys(mounts, Path(script_path).parent, mem_gb) + [
            YOSYS_IMAGE, YOSYS_IN_IMAGE, "-q", "-l", str(log_path), "-s", str(script_path)]
    cache = ElabCache.open(script_path)
    if cache is not None and cache.fetch(log_path):
        return
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if r.returncode != 0:
        tail = (r.stderr or "")[-3000:] + (Path(log_path).read_text()[-3000:] if Path(log_path).exists() else "")
        raise ElabError(f"yosys failed (rc {r.returncode}):\n{tail}")
    if cache is not None:
        cache.store(log_path)


INCLUDE_RE = re.compile(r'`include\b[ \t]*(?:"([^"\n]+)"|<([^>\n]+)>)?')


class ElabCache:
    """BIND-ELAB-PAR 11-23: opt-in content-hash cache of one Yosys elab ($OT_BIND_ELAB_CACHE = a directory).

    Key = sha256 over the Yosys script with the elab out dir written as @OUT@, the Yosys identity (OT_BIND_YOSYS bytes,
    else the docker image id), and for every file the script reads or `includes: its place (@OUT@/..., else its absolute
    path and its path relative to the out dir, which slang writes into src attributes) and bytes.  So a later compose
    in a sibling out dir hits when no RTL, netlist or define changed.  One changed source misses: the elab is one
    die-wide Yosys run, there is no per-type result to reuse.  An output that names its out dir (native frontend src
    attributes) only hits in the same out dir.
    Not cached (plain Yosys run): an `include that is a macro or resolves nowhere, a source that loads data files
    ($readmem*, $fopen), sources that change while Yosys runs, a store past $OT_BIND_ELAB_CACHE_GB (default 100) or
    leaving under 200 GB free.  Nothing here deletes a cache entry.  A hit is verified against its recorded sha256."""
    MIN_FREE_GB = 200

    def __init__(self, root, script_path, out_json, yid):
        self.root = Path(root)
        self.script, self.out_json, self.yid = Path(script_path), Path(out_json), yid
        self.key = self._key()
        self.dir = self.root / self.key[:2] / self.key if self.key else None

    @staticmethod
    def _sha(path):
        import hashlib
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for blk in iter(lambda: f.read(1 << 22), b""):
                h.update(blk)
        return h.hexdigest()

    @classmethod
    def open(cls, script_path):
        root = os.environ.get("OT_BIND_ELAB_CACHE", "").strip()
        if not root or root.lower() in ("0", "off", "no"):
            return None
        try:
            outs = re.findall(r"^write_json\s+(\S+)\s*$", Path(script_path).read_text(), re.M)
            exe = bind_yosys()
            if exe:
                yid = "exe:" + cls._sha(shutil.which(exe) or exe)
            else:
                r = subprocess.run(["docker", "image", "inspect", "--format", "{{.Id}}", YOSYS_IMAGE],
                                   capture_output=True, text=True)
                yid = "image:" + r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None
            if len(outs) != 1 or yid is None:
                return None
            c = cls(root, script_path, outs[0], yid)
            return c if c.key else None
        except OSError:
            return None

    def _key(self):
        import hashlib
        out = str(self.out_json.parent)
        text = self.script.read_text()
        incs = [tok[2:] for tok in text.split() if tok.startswith("-I")]
        todo = [tok for tok in text.split() if tok.startswith("/") and tok != str(self.out_json) and Path(tok).is_file()]
        seen = {}
        while todo:
            f = todo.pop()
            if f in seen:
                continue
            body = Path(f).read_text(errors="replace")
            if "$readmem" in body or "$fopen" in body:
                return None
            seen[f] = self._sha(f)
            for m in INCLUDE_RE.finditer(body):
                name = m.group(1) or m.group(2)
                cands = [] if not name else ([Path(name)] if Path(name).is_absolute() else
                                             [Path(f).parent / name] + [Path(d) / name for d in incs])
                hit = next((c for c in cands if c.is_file()), None)
                if hit is None:
                    return None
                todo.append(str(hit))

        def place(x):
            x = str(x)
            return "@OUT@" + x[len(out):] if x == out or x.startswith(out + "/") else f"{x}|{os.path.relpath(x, out)}"
        norm = re.sub(re.escape(out) + r"(?=[/\s]|$)", "@OUT@", text)
        rec = [f"{place(d)}" for d in incs] + sorted(f"{place(f)}|{s}" for f, s in seen.items())
        return hashlib.sha256("\0".join(["bind-elab-cache-v3", self.yid, norm, *rec]).encode()).hexdigest()

    def fetch(self, log_path):
        tmp = self.out_json.with_name(self.out_json.name + ".cache_tmp")
        try:
            m = json.loads((self.dir / "meta.json").read_text())
            if m["key"] != self.key or (not m["relocatable"] and m["out_json"] != str(self.out_json)):
                return False
            shutil.copyfile(self.dir / "out.json", tmp)
            if self._sha(tmp) != m["sha256"]:
                return False
            os.replace(tmp, self.out_json)
            shutil.copyfile(self.dir / "yosys.log", log_path)
            return True
        except (OSError, ValueError, KeyError):
            return False
        finally:
            tmp.unlink(missing_ok=True)

    def _names_out(self):
        needle, tail = str(self.out_json.parent).encode(), b""
        with open(self.out_json, "rb") as f:
            for blk in iter(lambda: f.read(1 << 22), b""):
                if needle in tail + blk:
                    return True
                tail = blk[-len(needle):]
        return False

    def store(self, log_path):
        try:
            if self._key() != self.key:             # a source changed while Yosys ran
                return
            limit = float(os.environ.get("OT_BIND_ELAB_CACHE_GB") or 100)
            self.root.mkdir(parents=True, exist_ok=True)
            size = self.out_json.stat().st_size
            used = sum(f.stat().st_size for f in self.root.rglob("*") if f.is_file())
            if used + size > limit * (1 << 30) or \
                    shutil.disk_usage(self.root).free - size < self.MIN_FREE_GB * (1 << 30):
                return
            self.dir.mkdir(parents=True, exist_ok=True)
            for src, name in ((self.out_json, "out.json"), (log_path, "yosys.log")):
                tmp = self.dir / f"{name}.tmp{os.getpid()}"
                shutil.copyfile(src, tmp)
                os.replace(tmp, self.dir / name)
            tmp = self.dir / f"meta.json.tmp{os.getpid()}"
            tmp.write_text(json.dumps(dict(key=self.key, sha256=self._sha(self.dir / "out.json"),
                                           relocatable=not self._names_out(), out_json=str(self.out_json))) + "\n")
            os.replace(tmp, self.dir / "meta.json")
        except (OSError, ValueError):
            pass


def stage_keyer(base, out, pins=None):
    """Key that names a staged source file: the file's place under the source base or the elab out dir, never the
    absolute path.  The key's digest ends up in the staged file name, so in every yosys src attribute and, through
    asbuilt.glue_source_names, in the $src_ digest that orders collector bits: an absolute path made two binds of one
    plan differ by worktree location (DIE-S81-54 11-04, CAPEND normdiff3).

    pins = asbuilt.stage_hash_roots {"base": path, "out": path}: the roots of a published bind, so a rebind anywhere
    reproduces that bind's digests byte for byte.  A root without a pin keys by "<base|out>:<relative path>".
    A file under neither root keeps its absolute path as key; elab records those in stage_outside_roots."""
    pins = pins or {}
    bad = sorted(set(pins) - {"base", "out"})
    if bad or any(not isinstance(v, str) or not v for v in pins.values()):
        raise ElabError(f"asbuilt.stage_hash_roots takes non-empty string base/out only: {pins}")
    roots = [("out", Path(out).resolve()), ("base", Path(base).resolve())]    # out first: it may sit under base
    outside = set()

    def key(source):
        p = Path(source)
        for tag, root in roots:
            for cand in (p, p.resolve()):
                try:
                    rel = cand.relative_to(root)
                except ValueError:
                    continue
                return f"{pins[tag]}/{rel}" if tag in pins else f"{tag}:{rel}"
        outside.add(str(source))
        return str(source)
    key.outside = outside
    return key


def stage_src_key(base, out, pins=None):
    """Same place-not-path rule for a yosys src attribute: slang writes a file reached through `include relative to its
    cwd (the elab out dir), e.g. ../../wt/rtl/x.svh:3.1-3.9, so that text moves with the checkout.  A span under the base
    becomes base-relative, or with asbuilt.stage_hash_roots the exact text the published bind saw."""
    pins = pins or {}
    base, out = Path(base).resolve(), Path(out).resolve()

    def one(span):
        m = re.fullmatch(r"(.*?)(:[0-9][0-9.\-]*)?", span)
        path, pos = m.group(1), m.group(2) or ""
        if not (path.startswith("../") or path.startswith("/")):
            return span
        try:
            rel = Path(os.path.normpath(out / path)).relative_to(base)
        except ValueError:
            return span
        if "base" in pins and "out" in pins:
            return os.path.relpath(f"{pins['base']}/{rel}", pins["out"]) + pos
        return f"base:{rel}{pos}"

    return lambda src: "|".join(one(s) for s in src.split("|")) if isinstance(src, str) else src


def structural_sources(files, keep, out, key=str):
    """Interface-only leaf bodies even when co-hosted with structural wrappers.

    Slang resolves missing private-body references before applying its blackbox
    attribute, so the same selective source abstraction used by native elab must
    happen before parsing. Original files remain the verification source set.
    """
    import hashlib
    out.mkdir(parents=True, exist_ok=True)
    staged = []
    for name in files:
        source = Path(name)
        text = _strip(source.read_text())
        interfaces = Path(lib_stubs([name], out / "interfaces.sv")).read_text()
        stubs = {}
        for match in MOD_RE.finditer(interfaces):
            end = interfaces.index("endmodule", match.end()) + len("endmodule")
            stubs[match.group(1)] = interfaces[match.start():end]
        edits = []
        for match in MOD_RE.finditer(text):
            if match.group(1) not in keep:
                end = text.index("endmodule", match.end()) + len("endmodule")
                edits.append((match.start(), end, stubs[match.group(1)]))
        for start, end, replacement in reversed(edits):
            text = text[:start] + replacement + text[end:]
        dest = out / (hashlib.sha256(key(source).encode()).hexdigest()[:12] + "_" + source.name)
        dest.write_text(text)
        staged.append(str(dest))
    return staged


def string_parameter_compat(files, out, key=str):
    """Stage typed string parameters for native Yosys, preserving literal defaults.

    Enabled only by asbuilt.string_parameter_compat; real verification sources
    remain unchanged. Native read_verilog accepts untyped string-valued parameters.
    """
    import hashlib
    staged, record = [], []
    for name in files:
        f = Path(name)
        text = f.read_text()
        fixed = re.sub(r"\b(parameter|localparam)\s+string\b", r"\1", text)
        if fixed == text:
            staged.append(str(f))
            continue
        out.mkdir(parents=True, exist_ok=True)
        dest = out / (hashlib.sha256(key(f).encode()).hexdigest()[:12] + "_" + f.name)
        dest.write_text(fixed)
        staged.append(str(dest))
        record.append(dict(original=str(f), staged=str(dest)))
    return staged, record


KEEP_TOP = "bind_elab_keep.sv"             # generated wrapper top, no source


def stage_netlists(ab, base, out):
    """the die tops as the front end reads them: unpacked, masters renamed by asbuilt.alias -> paths (a changed file is written to out)"""
    nl = []
    for f in ab["netlist"]:
        fp = Path(f) if Path(f).is_absolute() else Path(base) / f
        if fp.name.endswith(".gz"):
            import gzip
            dst = out / fp.name[:-3]
            dst.write_bytes(gzip.open(fp).read())
            fp = dst
        nl.append(str(fp))
    alias = ab.get("alias", {})
    if alias:
        # GEN die masters that are aliases of an RTL module (same ports, no parameters): renamed in a copy of the die top
        rx = re.compile(r"^(\s*)(" + "|".join(re.escape(a) for a in sorted(alias, key=len, reverse=True)) + r")(?=\s)", re.M)
        for i, f in enumerate(nl):
            t = Path(f).read_text(errors="replace")
            t2 = rx.sub(lambda m: m.group(1) + alias[m.group(2)], t)
            if t2 != t:
                dst = out / ("aliased_" + Path(f).name)
                dst.write_text(t2)
                nl[i] = str(dst)
    return nl


def include_files(files, inc_files=()):
    """the files `files` pull in with `include, transitively, found as the front end finds them (folder of the file, then the -I folders of yosys_script)
    -> ({path: sha256}, [names found nowhere: behind an `ifdef that is off, or a macro])"""
    incs = sorted({str(Path(f).parent) for f in [*files, *inc_files]})
    todo, seen, got, lost = [str(f) for f in files], set(), {}, set()
    while todo:
        f = todo.pop()
        if f in seen:
            continue
        seen.add(f)
        for m in INCLUDE_RE.finditer(_strip(Path(f).read_text(errors="replace"))):
            name = m.group(1) or m.group(2)
            hit = next((c for c in [Path(f).parent / name] + [Path(d) / name for d in incs] if c.is_file()), None) if name else None
            if hit is None:
                lost.add(name or "(macro)")
                continue
            got[str(hit)] = ElabCache._sha(hit)
            todo.append(str(hit))
    return got, sorted(lost)


def elab_settings(ab, base):
    """what an elaboration takes from the manifest besides its source files (elab_fresh.py compares it before a bind reuses the netlist)"""
    pvar = {r["module"] for r in ab.get("substitute_parent", [])}
    top = "bind_elab_keep" if pvar else ab["top"]
    return dict(defines=sorted({d.removeprefix("-D") for d in ab.get("defines", [])}), frontend=ab.get("frontend", "native"), top=top,
                keep=sorted({ab["top"], top} | set(ab.get("dissolve", [])) | set(ab.get("substitute", {})) | pvar),
                collect_memories=bool(ab.get("collect_memories")), lib_stubs=bool(ab.get("lib_stubs", True)), alias=ab.get("alias", {}),
                substitute=ab.get("substitute", {}), substitute_parent=ab.get("substitute_parent", []),
                string_parameter_compat=bool(ab.get("string_parameter_compat", False)),
                slang_parameterized_blackboxes=sorted(ab.get("slang_parameterized_blackboxes", [])),
                hard_params=load_hard_params(ab.get("hard_params", []), base=base) if ab.get("lib_stubs", True) else {})


def elab(ab, base, out_dir, mem_gb=32, idx=None, on_sources=None):
    """on_sources(tops, full, lib): called once the recorded source lists are final, before Yosys runs (BIND-ELAB-PAR:
    the per-type define variants start alongside this elab)."""
    out = Path(out_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    ab = dict(ab)
    asked = elab_settings(ab, base)
    nl = ab["netlist"] = stage_netlists(ab, base, out)
    alias = ab.get("alias", {})
    tops, full, lib, rec = plan_sources(ab, base, idx, shim_dir=out)
    rec["aliased"] = alias
    if any(re.match(r"dsdv_svc_rs(_pvso_entry)?_fv_", m) for m in ab.get("dissolve", [])):
        # S81-SVC-H8W 11-20 (J3 r7: 26,540 live gather bits tied by a silent H16 -> H8 port resize): the service-slice
        # chain and the die netlist's svc instances must agree bit for bit under the manifest's H (fails closed)
        import sys as _sys
        if str(Path(__file__).resolve().parent) not in _sys.path:
            _sys.path.insert(0, str(Path(__file__).resolve().parent))
        import svc_width_gate as SWG
        svc_src = [f for f in list(full) + list(lib) + list(tops) if SWG.SVC_FILE.search(f)]
        defs = [d.removeprefix("-D") for d in ab.get("defines", [])]
        bb = pbb = ()
        if ab.get("frontend", "native") == "slang":
            names = set(SWG.library([SWG.prep(Path(f).read_text(errors="replace"), defs, Path(f), sorted({Path(x).parent for x in svc_src}))
                             for f in svc_src]))
            bb = names - set(ab.get("dissolve", [])) - {ab["top"]}
            pbb = set(ab.get("slang_parameterized_blackboxes", []))
        r = SWG.run(Path(base), defs, svc_src, SWG.DEFAULT_MODULES, nl[0] if nl else None, bb, pbb)
        (out / "svc_width_gate.json").write_text(json.dumps(r, indent=1) + "\n")
        rec["svc_width_gate"] = {k: v for k, v in r.items() if k != "examples"}
        # COORD 11-20: every finding fails closed at every H (width mismatch, unknown port, unresolved width, and a
        # shared slang blackbox interface: dsdv_svc_mem_ar must be in slang_parameterized_blackboxes)
        if any(f.endswith("portfix178/dsdv_svc_rs_fv.sv") for f in svc_src):
            # FRESH (FABLE-PD-S81-SVC-0245): the PORTFIX overlays are generator outputs; a copy the generator did not just
            # write stops the bind (J3 r7: a 10-25 H16 hand copy shadowed the H-aware form)
            gen = Path(__file__).resolve().parents[1] / "s81_dv" / "svc_rs" / "svc_rs_faces.py"
            fr = subprocess.run([_sys.executable, "-I", str(gen), "--root", str(base), "--check", "--only-portfix"],
                                capture_output=True, text=True)
            rec["svc_portfix_fresh"] = dict(rc=fr.returncode, out=(fr.stdout + fr.stderr)[-400:])
            if fr.returncode != 0:
                raise ElabError(f"svc PORTFIX overlays are stale (regenerate: tools/s81_dv/svc_rs/svc_rs_faces.py): "
                                f"{(fr.stdout + fr.stderr)[-400:]}")
        if r["verdict"] != "PASS":
            raise ElabError(f"svc_width_gate FAIL (H{r['H']}): {json.dumps({k: v for k, v in r.items() if k != 'examples'})} "
                            f"{json.dumps(r['examples'])[:1500]}")
    if ab.get("release_full"):
        rf_idx = idx if idx is not None else module_index(ab.get("rtl_roots", ["rtl"]), ab.get("files", []), base)
        rf_prefer = [str(Path(base) / f) if not Path(f).is_absolute() else f for f in ab.get("prefer", [])]
        rec["release_full"] = release_full_check(ab, base, rf_idx, rf_prefer)
    pvar = sorted({r["module"] for r in ab.get("substitute_parent", [])})
    if pvar:
        # keep the per-instance parent variants through `hierarchy -top`: a wrapper top instantiates the die and each
        wt = out / KEEP_TOP
        wt.write_text("// GENERATED by bind_elab.py: keeps asbuilt.substitute_parent variants elaborated\n"
                      "module bind_elab_keep ();\n" + f"    {ab['top']} u_die ();\n" +
                      "".join(f"    {m} u_v{i} ();\n" for i, m in enumerate(pvar)) + "endmodule\n")
        tops = tops + [str(wt)]
        ab["_elab_top"] = "bind_elab_keep"
    if on_sources is not None:
        on_sources(list(tops), list(full), list(lib))
    js = out / "asbuilt.json"
    sc = out / "asbuilt.ys"
    ylib = lib
    if ab.get("lib_stubs", True):
        hp = load_hard_params(ab.get("hard_params", []), base=base)
        ylib = [lib_stubs(lib, out / "asbuilt_lib_stubs.sv", hp)] if lib else []
        rec["hard_params"] = dict(files=list(ab.get("hard_params", [])), masters=hp)
    elif ab.get("hard_params"):
        raise ElabError("hard_params needs lib_stubs (the real leaf files would elaborate with RTL defaults)")
    parse_tops, parse_full, parse_lib = tops, full, ylib
    stage_key = stage_keyer(base, out, ab.get("stage_hash_roots"))
    if ab.get("frontend", "native") == "slang":
        keep_bodies = ({ab['top'], ab.get('_elab_top', ab['top'])} | set(ab.get('dissolve', []))
                       | set(ab.get('substitute', {})) | set(pvar))
        parse_tops = structural_sources(tops, keep_bodies, out / "structural_tops", key=stage_key)
        parse_full = structural_sources(full, keep_bodies, out / "structural_full", key=stage_key)
    if ab.get("string_parameter_compat", False):
        compat = out / "string_parameter_compat"
        parse_tops, rt = string_parameter_compat(parse_tops, compat, key=stage_key)
        parse_full, rf = string_parameter_compat(parse_full, compat, key=stage_key)
        parse_lib, rl = string_parameter_compat(parse_lib, compat, key=stage_key)
        rec["string_parameter_compat"] = rt + rf + rl
    if ab.get("slang_parameterized_blackboxes"):
        if ab.get("frontend", "native") != "slang":
            raise ElabError("slang_parameterized_blackboxes requires the slang frontend")
        import bind_slang_abi as ABI
        keep = ({ab['top'], ab.get('_elab_top', ab['top'])} | set(ab.get('dissolve', []))
                | set(ab.get('substitute', {})) | set(pvar))
        nt, nf = len(parse_tops), len(parse_full)
        try:
            staged, records = ABI.stage(parse_tops + parse_full + parse_lib, keep,
                ab["slang_parameterized_blackboxes"], out / "parameterized_interfaces", MOD_RE, _strip, _match,
                key=stage_key)
        except ValueError as e:
            raise ElabError(str(e)) from e
        parse_tops, parse_full, parse_lib = staged[:nt], staged[nt:nt+nf], staged[nt+nf:]
        rec["parameterized_interfaces"] = records
    rec["stage_outside_roots"] = sorted(stage_key.outside)
    rec["selected_parameter_overrides"] = validate_selected_parameters(parse_tops, parse_full, parse_lib,
                                                                       ab.get("defines", []))
    sc.write_text(yosys_script(ab, parse_tops, parse_full, parse_lib, js, inc_files=lib + tops + full))
    mounts = [out, Path(base).resolve(), REPO] + [Path(f).parent for f in tops + full + lib]
    roots = sorted({str(Path(m).resolve()) for m in mounts}, key=len)
    mounts = [m for i, m in enumerate(roots) if not any(m.startswith(r + "/") for r in roots[:i])]
    run_yosys(sc, out / "asbuilt.yosys.log", mounts, mem_gb)
    if ab.get("slang_parameterized_blackboxes"):
        try:
            rec["parameterized_interface_restore"] = ABI.restore(js, ab["slang_parameterized_blackboxes"])
        except ValueError as e:
            raise ElabError(str(e)) from e
    import bind_files as BF
    BF.supersede(js)                 # a packed netlist of an earlier elaboration must not stand in for this one
    rec.update(json=str(js), script=str(sc), top=ab["top"])
    # ASBUILT-SRC-PORTABLE-1129: the record names its tree root and every source's content hash, so a reused ELAB read on
    # another host / tree copy maps its absolute paths onto that tree and proves the content (portable_sources)
    rec.update(base=str(Path(base).resolve()), sha256=_source_shas(tops + full + lib), settings=asked)
    rec["includes"], rec["includes_not_found"] = include_files(tops + full + lib)
    (out / "asbuilt_sources.json").write_text(json.dumps(dict(rec, tops=tops, full=full, lib=lib), indent=1))
    return rec


def _source_shas(paths):
    import hashlib
    out = {}
    for f in dict.fromkeys(str(x) for x in paths):
        try:
            out[f] = hashlib.sha256(Path(f).read_bytes()).hexdigest()
        except OSError:
            pass
    return out


def portable_sources(rec, base=None, repo=None):
    """ASBUILT-SRC-PORTABLE-1129 (S81 formE r7: the reused ELAB named s81-allfix-int/c9seal_tree, a tree only on intel1; on
    epyc8 TYPE_DEFINE_NOEFFECT read the missing LEP files as empty: 15 false NOT_SELECTED).  An asbuilt_sources.json record
    -> (record with tops / full / lib mapped to files readable here, [missing path]).  A path that does not exist is mapped
    onto `base` (then the repo) through the record's own `base` root, else at its first /rtl/ or /physical/ component; a
    mapped file counts only when the record's sha256 for it (newer records) matches.  Existing paths are kept as recorded."""
    import hashlib
    repo = REPO if repo is None else repo
    old = str(rec.get("base") or "").rstrip("/")
    shas = rec.get("sha256") or {}
    roots = [str(r) for r in (base, repo) if r]
    out, missing = dict(rec), []

    def cands(p):
        rels = []
        if old and p.startswith(old + "/"):
            rels.append(p[len(old) + 1:])
        for marker in ("/rtl/", "/physical/"):
            i = p.find(marker)
            if i >= 0:
                rels.append(p[i + 1:])
        for r in roots:
            for rel in dict.fromkeys(rels):
                yield os.path.join(r, rel)

    def one(p):
        p = str(p)
        if os.path.exists(p):
            return p
        want = shas.get(p)
        for c in cands(p):
            if not os.path.isfile(c):
                continue
            if want and hashlib.sha256(Path(c).read_bytes()).hexdigest() != want:
                continue
            return c
        missing.append(p)
        return p

    for k in ("tops", "full", "lib"):
        if isinstance(rec.get(k), list):
            out[k] = [one(p) for p in rec[k]]
    return out, missing


BIND_SOURCES = "bind_sources.json"


def bindf_record(out, base, paths):
    """BINDF-PORTABLE-1129 (S81-INT-R3 D3: bind.f named 109 sources under s81-allfix-int/c9seal_tree/rtl, a tree later removed; every
    bind.f line is an absolute host-local path): beside OUT/bind.f, record the tree root the bind read and each source's sha256, so a
    reader on another host / tree copy maps the paths and proves the content (bindf_paths), as asbuilt_sources.json does."""
    rec = {"schema": "bind-sources.v1", "base": str(Path(base).resolve()) if base else "", "sha256": _source_shas(paths)}
    (Path(out) / BIND_SOURCES).write_text(json.dumps(rec, indent=1) + "\n")
    return rec


def bindf_paths(out, base=None, repo=None):
    """BINDF-PORTABLE-1129: OUT/bind.f -> ([path readable here], [missing path]).  A line that exists is kept; a missing one maps onto
    `base` / the repo through the recorded root (OUT/bind_sources.json) or its /rtl/ | /physical/ component, and counts only when the
    recorded sha256 matches (portable_sources).  Relative lines are read under `base`.  A bind without bind.f -> ([], [])."""
    f = Path(out) / "bind.f"
    if not f.is_file():
        return [], []
    try:
        rec = json.loads((Path(out) / BIND_SOURCES).read_text())
    except (OSError, ValueError):
        rec = {}
    lines = [ln if Path(ln).is_absolute() or not base else str(Path(base) / ln) for ln in f.read_text(errors="replace").split()]
    got, missing = portable_sources({"full": lines, "base": rec.get("base"), "sha256": rec.get("sha256") or {}}, base, repo)
    return got["full"], missing


# ------------------------------------------------------------------------------------------------ flatten
def _pval(v):
    """Yosys JSON parameter value -> (verilog literal, python value)."""
    if isinstance(v, int):
        return str(v), v
    if isinstance(v, str) and re.fullmatch(r"[01xz]+", v) and v:
        w = len(v)
        if "x" in v or "z" in v:
            return f"{w}'b{v}", v
        n = int(v, 2)
        if w == 32:
            s = n - (1 << 32) if n >> 31 else n
            return str(s), s
        return f"{w}'b{v}", n
    if isinstance(v, str):
        s = v[:-1] if v.endswith(" ") else v       # Yosys marks a string that looks like bits with a trailing space
        return '"' + s.replace('"', '\\"') + '"', s
    return str(v), v


class Cell:
    __slots__ = ("path", "module", "params", "ports", "dirs", "kind", "ytype", "yparams", "src", "keep")

    def __init__(self, path, module, params, ports, dirs, kind, ytype=None, yparams=None, src=None, keep=False):
        self.path, self.module, self.params, self.ports, self.dirs, self.kind = path, module, params, ports, dirs, kind
        self.ytype, self.yparams, self.src, self.keep = ytype, yparams, src, keep


def _attr_true(v):
    """a Yosys JSON attribute value set (keep = "true" from slang, "000...1" from read_verilog)"""
    v = str(v if v is not None else "").strip().lower()
    return v not in ("", "0", "false") and not re.fullmatch(r"0+", v)


GLUE_FF = ("$dff", "$adff", "$sdff", "$dffe", "$adffe", "$sdffe", "$sdffce", "$aldff", "$aldffe")


class Flat:
    """flattened netlist: cells (leaf | glue | unknown) with global per-bit nets; top ports."""

    def __init__(self):
        self.parent = []
        self.cells = []
        self.top_ports = {}          # name -> (dir, [net])
        self.const_drivers = {}      # net -> (const, where): a constant assigned inside a dissolved module
        self.dissolved = {}          # path -> module
        # BIND-UNDRIVEN-IN 11-23: leaf ytype -> ({input port: declared width}, exact).  Yosys omits an unconnected port
        # from a cell's connections, so the port list of the MASTER is the only record of it; exact = False when the
        # master is an unspecialized blackbox stub (widths at default parameters, an instance override may differ)
        self.leaf_inputs = {}

    def new(self, n):
        b = len(self.parent)
        self.parent.extend(range(b, b + n))
        return b

    def find(self, x):
        p = self.parent
        r = x
        while p[r] != r:
            r = p[r]
        while p[x] != r:
            p[x], x = r, p[x]
        return r

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[max(a, b)] = min(a, b)

    def canon(self):
        for c in self.cells:
            for pn, bits in c.ports.items():
                c.ports[pn] = [b if isinstance(b, str) else self.find(b) for b in bits]
        for k, (d, bits) in list(self.top_ports.items()):
            self.top_ports[k] = (d, [b if isinstance(b, str) else self.find(b) for b in bits])
        self.const_drivers = {self.find(k): v for k, v in self.const_drivers.items()}
        for rec in getattr(self, 'instances', {}).values():
            for port in rec['ports'].values():
                port['bits'] = [b if isinstance(b, str) else self.find(b) for b in port['bits']]


def flatten(yjs, top, parent_variants=(), retain_hierarchy_ports=False):
    """parent_variants: [{"inst": regex on the hierarchical path, "module": M}] -- a dissolved parent instance is
    elaborated as variant M (its ports a subset): connections to ports M lacks are dropped (recorded: literal or net),
    ports M adds stay unconnected (recorded).
    retain_hierarchy_ports is default off. True retains all dissolved-parent
    interfaces; an iterable retains only those exact instance paths in
    F.instances, with effective literal parameters and canonical global nets.
    This metadata does not allocate nets or change the default flattened graph.
    """
    mods = yjs["modules"]
    F = Flat()
    if retain_hierarchy_ports:
        F.instances = {}
    requested_instances = None if retain_hierarchy_ports is True else set(retain_hierarchy_ports or ())
    F.parent_variants = []
    pv = [(re.compile(r["inst"]), r["module"]) for r in parent_variants]
    byname = {}
    for k, m in mods.items():
        byname.setdefault(m.get("attributes", {}).get("hdlname", k), k)
    if top not in mods:
        raise ElabError(f"top {top} not in the Yosys netlist")

    def orig(mname):
        m = mods.get(mname)
        if m is None:
            return mname
        return m.get("attributes", {}).get("hdlname", mname)

    # Every instance of an elaborated module has the same local net table and
    # keep annotations. Cache these scans without changing traversal or net IDs.
    from functools import cache

    @cache
    def local_shape(mname):
        nets = mods[mname].get("netnames", {}).values()
        nb = max((b + 1 for nn in nets for b in nn["bits"] if isinstance(b, int)), default=0)
        # KEEP-THROUGH: a glue FF driving a kept bit is re-emitted with (* keep *).
        keep_bits = {b for nn in nets if _attr_true(nn.get("attributes", {}).get("keep"))
                     for b in nn["bits"] if isinstance(b, int)}
        return nb, keep_bits

    def walk(mname, path, portmap, instance_params=None):
        """portmap: {local bit: global net or const} for the module's port bits"""
        m = mods[mname]
        nb, keep_bits = local_shape(mname)
        base = F.new(nb)

        def g(b):
            if isinstance(b, str):
                return b
            if b in portmap:
                return portmap[b]
            return base + b
        if retain_hierarchy_ports and (requested_instances is None or path in requested_instances):
            params = {k: _pval(v)[0] for k, v in m.get('parameter_default_values', {}).items()}
            params.update({k: _pval(v)[0] for k, v in (instance_params or {}).items()})
            F.instances[path] = dict(master=orig(mname), params=params,
                ports={pn: dict(dir=p['direction'], bits=[g(b) for b in p['bits']])
                       for pn, p in m.get('ports', {}).items()})
        for c_name, c in m.get("cells", {}).items():
            # Yosys names glue cells $type$<absolute src path>:<line>$<n>: keep the file name only (stable names)
            c_name = re.sub(r"\$(/[^$:]*/)([^/$:]+:)", r"$\2", c_name)
            cpath = f"{path}.{c_name}" if path else c_name
            ct = c["type"]
            conns = {pn: [g(b) for b in bits] for pn, bits in c["connections"].items()}
            if ct in mods and "blackbox" not in mods[ct].get("attributes", {}):
                vm = next((mm for rx, mm in pv if rx.fullmatch(cpath)), None)
                if vm is not None:
                    vk = byname.get(vm)
                    if vk is None or "blackbox" in mods[vk].get("attributes", {}):
                        raise ElabError(f"substitute_parent {cpath} -> {vm}: variant not elaborated")
                    vp = mods[vk].get("ports", {})
                    rec = dict(inst=cpath, master=orig(ct), variant=vm, dropped_literal_bits=0, dropped_net_ports=[],
                               new_unconnected_ports=sorted(p for p in vp if p not in conns))
                    for pn in [p for p in conns if p not in vp]:
                        bits = conns.pop(pn)
                        if all(isinstance(b, str) for b in bits):
                            rec["dropped_literal_bits"] += len(bits)
                        else:
                            rec["dropped_net_ports"].append(pn)
                    F.parent_variants.append(rec)
                    ct = vk
                sub = mods[ct]
                pm = {}
                for pn, p in sub.get("ports", {}).items():
                    pb = p["bits"]
                    cb = conns.get(pn, ["z"] * len(pb))
                    for i, b in enumerate(pb):
                        x = cb[i] if i < len(cb) else "z"
                        if isinstance(b, str):
                            # a constant on the child side of a port: the parent net is driven by a constant
                            if not isinstance(x, str):
                                F.const_drivers[x] = (b, f"{cpath}.{pn}[{i}]")
                            continue
                        if b in pm:
                            y = pm[b]
                            if x == "z" and not isinstance(y, str):
                                # an output the parent leaves open ('z') that the child aliases to another port's net
                                # (e.g. assign ck_rt = {8{clk}}): open, not a constant driver of that net (BINDER4)
                                continue
                            if isinstance(x, str) or isinstance(y, str):
                                if not isinstance(x, str):
                                    F.const_drivers[x] = (y, f"{cpath}.{pn}[{i}]")
                                elif not isinstance(y, str):
                                    F.const_drivers[y] = (x, f"{cpath}.{pn}[{i}]")
                            else:
                                F.union(x, y)
                        else:
                            pm[b] = x
                F.dissolved[cpath] = orig(ct)
                walk(ct, cpath, pm, {} if vm is not None else c.get("parameters", {}))
                continue
            if ct.startswith("$") and ct not in mods:
                kp = ct in GLUE_FF and (_attr_true(c.get("attributes", {}).get("keep"))
                                        or any(isinstance(b, int) and b in keep_bits for b in c["connections"].get("Q", [])))
                F.cells.append(Cell(cpath, ct, {}, conns, dict(c.get("port_directions", {})), "glue", ct,
                                    dict(c.get("parameters", {})), c.get("attributes", {}).get("src"), keep=kp))
                continue
            if ct in mods:
                sub = mods[ct]
                params = {k: _pval(v)[0] for k, v in sub.get("parameter_default_values", {}).items()} \
                    if ct.startswith("$paramod") else {k: _pval(v)[0] for k, v in c.get("parameters", {}).items()}
                F.cells.append(Cell(cpath, orig(ct), params, conns, dict(c.get("port_directions", {})), "leaf", ct))
                if ct not in F.leaf_inputs:
                    F.leaf_inputs[ct] = ({pn: len(p["bits"]) for pn, p in (sub.get("ports") or {}).items()
                                          if p.get("direction") == "input"}, ct.startswith("$paramod"))
            else:
                params = {k: _pval(v)[0] for k, v in c.get("parameters", {}).items()}
                F.cells.append(Cell(cpath, ct, params, conns, {}, "unknown", ct))
        # constant drivers assigned to internal nets of this module: netnames whose bits are constants are folded by
        # Yosys into the connections (cells then see '0'/'1' directly), so nothing else to record here.
        return base

    m = mods[top]
    pm = {}
    for pn, p in m.get("ports", {}).items():
        bits = []
        for b in p["bits"]:
            if isinstance(b, str):
                bits.append(b)
                continue
            if b not in pm:
                pm[b] = F.new(1)
            bits.append(pm[b])
        F.top_ports[pn] = (p["direction"], bits)
    walk(top, "", pm)
    F.canon()
    return F
