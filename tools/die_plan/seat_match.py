#!/usr/bin/env python3
"""SEAT-MATCH (SEAT-MATCH-AUDIT 11-24): plan relay_sites keys against the bound RTL, statically (no synthesis).

Why: a plan relay_sites row names a register of the bound module.  When a later bind / RTL event renames, re-depths or drops that
register the row stays in the plan, seats nothing, and the live register falls to free placement; until now only the place log said so
(QC sle_ctl: 16,442 of 70,623 keys; 15,996 of them u_pd<D>_<bus>_<bit> chains the R8 strap pass had replaced by u_r8b_strap_* banks,
whose 3,216 + 9,216 + 4,352 + 1,506 flops had no seat).  The check reads the bound module text only: instance names and, for the station
primitives (ot_dp_dly / ot_dp_dly_keep W D, ot_dp_dly_cnt W DMAX, ot_dp_st W), the registers each instance holds.

Verdict per key (first path component C, rest R):
  OK        C is an instance and R is a register it holds (or C is an instance key)
  UNKNOWN   C is an instance of another module (its inside is not read), or C is a name a kit RTL pass derives from a bound instance
            or from a bound net (__suffix, _u_r<k>_<j> tail copies, u_y_* relays, u_pd<L>_ram_* leads): not judged
  DEAD-INST C is no instance and no identifier of the bound module, and derives from none
  DEAD-REG  C is a station primitive without that register (stage past the depth, bit past the width, q of a strap-count bank)
  CONFLICT  '/' and '.' spellings of one register at DIFFERENT sites (QC st_a x10: 128 registers each, 214 um apart)
A DEAD-REG q[b] of an ot_dp_dly_cnt is OK-CNT (kit_istations RELAY-CNT seats the last kept stage).  DEAD u_pd<D>_<bus>_<bit> rows
carry the strap banks now fed by <bus>_q as a hint.

Child modules (C-SEATMATCH-SRC, SEATUNK 11-28): a bind OUT/rtl holds only the per-type wrappers the bind EMITS (<type>_part.sv,
bind_cells.sv); the leaf / child modules (qkd_ectl3_kiss_st_cols, ot_async_fifo, ...) stay in the source tree and reach the kit through
kit-rtl's closure.  With a bind OUT dir, source_modules() resolves a child the way that closure does (the bound wrappers first, then
bind.f / manifest `prefer` / extra_lib, the manifest rtl_roots + files, then the tree-wide rtl/ index when it holds ONE non-sim definition
or a preferred one).  A hard macro (macro view or plan hard_cores lef), an ambiguous pick or a module with no source stays unresolved, so
its keys stay UNKNOWN.  KV D 5bee: 99,261 of 104,398 UNKNOWN keys sat in modules defined in bind.f but absent from OUT/rtl.

  seat_match.py PLAN BIND_RTL_DIR [--types T1,T2] [--json OUT] [--fail]      per-type counts, DEAD / CONFLICT groups
                                    (BIND_RTL_DIR = a bind OUT/rtl: children are read through source_modules(OUT))
  seat_match.py --kit KIT_DIR                                             the same for a generated kit (istations.tcl vs its RTL)
  seat_match.py prune PLAN BIND_RTL_DIR OUT LEDGER [--types ...]             drops DEAD-INST / DEAD-REG rows only (ledger lists each)
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

PRIM = {"ot_dp_dly", "ot_dp_dly_keep", "ot_dp_dly_cnt", "ot_dp_st"}
INST = re.compile(r"(?m)^\s*(?:\(\*.*?\*\)\s*)?([A-Za-z_]\w*)\s*(?:#\s*\(((?:[^()]|\([^()]*\))*)\)\s*)?([A-Za-z_]\w*)\s*\(")
PARAM = re.compile(r"\.\s*(\w+)\s*\(\s*(\d+)\s*\)")
NOT_MOD = {"module", "assign", "wire", "reg", "input", "output", "function", "if", "for", "generate", "begin", "case", "always",
           "initial", "localparam", "parameter", "logic", "else", "end", "genvar", "integer"}
DEAD = ("DEAD-INST", "DEAD-REG", "CONFLICT")
# P-FALSE-GREEN / C-RELAY-SEAT-KEYMISS (R3-GATEFAIL 11-27): a key nobody could judge is not a pass.  The KIT read (kit_lines, consumed by
# the blocking kit_gen_lint seat_miss check) fails on DEAD and on UNKNOWN; `prune` still drops DEAD rows only.
FAILING = DEAD + ("UNKNOWN",)
# names kit RTL passes / the bind derive from a bound name: the stem decides nothing about the register
DERIVED = re.compile(r"(__\w+|_u_r\d+_\d+)$")
KITPASS = re.compile(r"^(u_y_|u_pd\d+_ram_|u_rg\d|u_ring\b)")
IST = re.compile(r"^u_ist_(.+)_(\d+)$")        # kit_istations inserts u_ist_<bus>_<j> for the plan's internal_stations (not in the bind RTL)


KRD_STAGE = re.compile(r"(u_(?:y|lk)_xd_.+)_(\d+)_(\d+)")


def krd_alias(base, ident):
    """C-LPAD-LEAFDN-SEAT-MISS-C085: kit_relay_depth (KIT-RD-1) names row k stage s `u_y_xd_<sid>_<port>_k<k>_<s>` (lockup latch u_lk_xd_...); plan
    relay_sites keys written before it say `u_y_xd_<sid>_<port>_<k>_<s>`.  The renamed instance of the SAME row and stage replaces it, only when that
    exact name is an identifier of the bound text (a stage past the chain, a wrong row, or any other u_y_ name stays dead).  -> name or None"""
    m = KRD_STAGE.fullmatch(base)
    cand = f"{m.group(1)}_k{m.group(2)}_{m.group(3)}" if m else None
    return cand if cand in ident else None


def bound_instances(text):
    """{instance: (module, {param: int})} of every module body of the bound file"""
    out = {}
    for m in INST.finditer(text):
        mod, par, name = m.group(1), m.group(2) or "", m.group(3)
        if mod in NOT_MOD or name in NOT_MOD:
            continue
        out[name] = (mod, {k: int(v) for k, v in PARAM.findall(par)})
    return out


def reg_ok(mod, par, rest):
    """True / False / None (not judged): does the primitive hold register path `rest` (without the leading separator)"""
    W, D = par.get("W", 1), par.get("D", par.get("DMAX"))
    m = re.fullmatch(r"(r|q|eq)(?:\[(\d+)\])?(?:\[(\d+)\])?", rest)
    if not m:
        return None
    reg, i, b = m.group(1), m.group(2), m.group(3)
    i = None if i is None else int(i)
    b = None if b is None else int(b)
    if mod == "ot_dp_st":
        return reg == "eq" or (reg == "q" and (i or 0) < W) or (reg == "r" and None)
    if D is None:
        return None
    if mod == "ot_dp_dly_cnt":
        if reg == "q":
            return "CNT" if b is None and (i or 0) < W else False
        return None if i is None else (i < D and (b is None or b < W))
    if reg == "q":
        return (i or 0) < W
    if reg == "r":
        if i is None:
            return None
        return i < D - 1 and (b or 0) < W
    return False


MODULE = re.compile(r"(?ms)^\s*module\s+(\w+)\b(.*?)^\s*endmodule\b")
_MODCACHE = {}


def module_index(rtl):
    """{module: body} of every *.sv / *.v of a bound-RTL dir (cached per dir), for descending into child modules"""
    key = str(rtl)
    if key not in _MODCACHE:
        idx = {}
        for f in sorted(Path(rtl).glob("*.sv")) + sorted(Path(rtl).glob("*.v")):
            try:
                for m in MODULE.finditer(f.read_text(errors="replace")):
                    idx.setdefault(m.group(1), m.group(2))
            except OSError:
                pass
        _MODCACHE[key] = idx
    return _MODCACHE[key]


SIM_FILE = re.compile(r"_sim\.s?v$")
MACRO_VIEW_DIRS = ("physical/asap7_memory_macros_v2", "physical/asap7_memory_macros", "physical/asap7_memory_macros_pa")   # bind.MACRO_VIEW_DIRS


class SourceModules(dict):
    """{module: body} read lazily: the bound RTL dir's own modules (they win), then a child resolved the way bind.py kit-rtl closes the kit
    (kit_closure: prefer = manifest prefer + extra_lib + OUT/bind.f; index = manifest rtl_roots + files + extra_lib + bind.f; else the
    tree-wide rtl/ index when it holds exactly one non-sim definition or a preferred one).  A hard macro, an ambiguous pick or no source
    -> None (not judged: the key stays UNKNOWN, which fails at the kit read).  `picked` {module: file or reason} is the receipt."""

    def __init__(self, own, idx, wide, prefer, macros):
        super().__init__(own)
        self.own, self.idx, self.wide, self.prefer, self.macros, self.picked = set(own), idx, wide, prefer, set(macros), {}
        self.type_macros = set()          # the hard_cores (lef) modules of the type being judged: black boxes in THAT kit only (scan sets it)

    def get(self, name, default=None):
        if name in self.own:
            return dict.__getitem__(self, name)
        if name in self.type_macros:
            self.picked.setdefault(name, "hard core of the type (black box in its kit)")
            return default
        if dict.__contains__(self, name):
            return dict.__getitem__(self, name)
        if name in self.picked:
            return default
        body = self._resolve(name)
        if body is None:
            return default
        self[name] = body
        return body

    def _resolve(self, n):
        import bind_elab as E
        if n in self.macros:
            self.picked[n] = "hard macro (black box in the kit)"
            return None
        cands, outside = list(self.idx.get(n, [])), False
        if not cands and n in self.wide:
            cands, outside = list(self.wide[n]), True
        if any(Path(f).parent.name == n and (Path(f).parent / f"{n}.lef").is_file() for f in cands):
            self.picked[n] = "hard macro (lef view)"
            return None
        sub = [f for f in cands if not SIM_FILE.search(f)] or cands
        pref = {str(Path(q).resolve()) for q in self.prefer}
        if outside and len(sub) > 1 and not any(str(Path(c).resolve()) in pref for c in sub):
            self.picked[n] = f"ambiguous: {len(sub)} definitions outside the index"
            return None
        try:
            f, amb = E.pick({n: sub}, n, self.prefer)
        except Exception as e:  # noqa: BLE001 - an unreadable preferred file: not judged, never a pass
            self.picked[n] = f"pick failed: {type(e).__name__}"
            return None
        if f is None or amb:
            self.picked[n] = "no source" if f is None else f"ambiguous: {len(set(sub))} definitions, none preferred"
            return None
        body = E.module_body(f, n)
        self.picked[n] = f
        return body or None


def _bind_base(out, manifest):
    """the source tree the bind elaborated: the root R of a bind.f path (.../R/rtl/... or .../R/physical/...) holding R/<manifest>"""
    seen = Counter()
    for ln in (Path(out) / "bind.f").read_text(errors="replace").split():
        for marker in ("/rtl/", "/physical/"):
            i = ln.find(marker)
            if i > 0:
                seen[ln[:i]] += 1
                break
    for r, _ in seen.most_common():
        if manifest and (Path(r) / manifest).is_file():
            return Path(r)
    return Path(seen.most_common(1)[0][0]) if seen else None


def source_modules(out):
    """SourceModules of one bind OUT dir (OUT/rtl, OUT/bind.f, the manifest named by provenance_bind.json); None without OUT/bind.f
    (a bare RTL dir: only its own modules are read)"""
    out = Path(out)
    if not (out / "bind.f").is_file():
        return None
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import bind_elab as E
    own = module_index(out / "rtl")
    try:
        prov = json.loads((out / "provenance_bind.json").read_text()).get("provenance") or {}
    except (OSError, ValueError):
        prov = {}
    base = _bind_base(out, prov.get("manifest"))
    try:
        ab = json.loads((base / prov["manifest"]).read_text()) if base and prov.get("manifest") else {}
    except (OSError, ValueError):
        ab = {}
    try:
        extra = json.loads((out / "bind_report.json").read_text()).get("extra_lib") or []
    except (OSError, ValueError):
        extra = []
    absf = lambda f: str(f) if Path(f).is_absolute() else str(base / f)
    bindf = [ln for ln in (out / "bind.f").read_text(errors="replace").split() if Path(ln).is_file()]
    prefer = [absf(f) for f in ab.get("prefer", [])] + [f for f in extra if Path(f).is_file()] + bindf
    prefer = [f for f in prefer if Path(f).exists()]
    idx = E.module_index(ab.get("rtl_roots", ["rtl"]), [absf(f) for f in ab.get("files", [])] + list(extra), str(base)) if base else {}
    for f in bindf:                       # every module of the bind's own file list is a candidate (the bind elaborated it from there)
        for n in E._module_names(Path(f).read_text(errors="replace")):
            idx.setdefault(n, [])
            if f not in idx[n]:
                idx[n].append(f)
    wide = E.module_index([str(base / "rtl")], [], str(base)) if base and (base / "rtl").is_dir() else {}
    macros = set()
    for r in MACRO_VIEW_DIRS:
        if base and (base / r).is_dir():
            macros |= {lef.stem for lef in (base / r).glob("*/*.lef") if lef.stem == lef.parent.name}
    return SourceModules(own, idx, wide, prefer, macros)


def type_hard_cores(t):
    """the modules a type's plan hard_cores rows bind to a view (lef): bind.plan_row_views, a black box in that type's kit"""
    return {str(hc.get("module") or hc.get("master") or Path(str(hc["lef"])).stem)
            for hc in (t.get("hard_cores") or []) if isinstance(hc, dict) and hc.get("lef")}


def child_ok(mod, rest, modules, depth=0):
    """True when path `rest` (registers / instances / generate labels, '.' or '/' separated) exists inside defined module `mod`; None when it can not be
    shown (undefined module = hard macro or black box, a name not found, depth).  Never False: an unresolved key stays UNKNOWN, which fails."""
    body = modules.get(mod)
    if body is None or depth > 8:
        return None
    parts = re.split(r"[./]", rest, maxsplit=1)
    c = re.sub(r"\[[^\]]*\]", "", parts[0])
    nxt = parts[1] if len(parts) > 1 else ""
    inst = bound_instances(body)
    if c in inst:
        m2, par = inst[c]
        if not nxt:
            return True
        if m2 in PRIM:
            return True if reg_ok(m2, par, nxt.replace("/", ".")) else None
        return child_ok(m2, nxt, modules, depth + 1)
    if c in set(re.findall(r"[A-Za-z_]\w*", body)):
        return True if not nxt else child_ok(mod, nxt, modules, depth + 1)       # a register / net, or a generate label scoping the rest
    return None


CLONE = re.compile(r"(.+)__rs\d+")


BOUND_PREFIX = re.compile(r"^u_bound[./]")


def clone_key(name):
    """C-SEATMATCH-CLONE-UBOUND (SEATUNK 11-28): a relay_split clone is named after the KIT flop (u_bound.<path>__rs<n>, kit_istations
    _split_call); its relay_sites key drops the wrapper prefix like every plan key (rs_place_all strips the first component when the
    name as written matches nothing).  KV core8n kv3_sys_c: 8 u_d2d_kv.u_core.u_reset_regions.rst_n[k]__rs<n> keys stayed UNKNOWN."""
    return BOUND_PREFIX.sub("", name)


def plan_clones(t):
    """names of the register copies a plan type's relay_split rows make: {flop key + '__rs<n>'}, in relay_sites key form (no u_bound.)"""
    return {clone_key(c["name"]) for r in (t.get("relay_split") or []) if isinstance(r, dict) for c in (r.get("clones") or [])
            if isinstance(c, dict) and c.get("name")}


def kit_clones(kit):
    """clone names of a generated kit, read from the rs_split_all call of istations.tcl"""
    out = set()
    for n in ("istations.tcl", "istations_post.tcl"):
        f = Path(kit) / n
        if f.is_file():
            for ln in f.read_text(errors="replace").splitlines():
                if ln.startswith("rs_split_all "):
                    out.update(clone_key(n) for n in re.findall(r"\{\{([^{}\s]+__rs\d+)\} \{\{", ln))
    return out


def judge(relay_sites, text, ist_buses=None, modules=None, clones=None):
    """{key: verdict} of one type.  text = the bound module file; ist_buses {bus: stations} = the plan stations the kit adds later (None: the
    text is the kit's own RTL, which has them)"""
    inst = bound_instances(text)
    ident = set(re.findall(r"[A-Za-z_]\w*", text))
    has_y = any(i.startswith("u_y_") for i in ident)
    twin = {}
    for k in relay_sites:
        twin.setdefault(k.replace("/", "."), []).append(k)
    out = {}
    for k, v in relay_sites.items():
        cm = CLONE.fullmatch(k)
        if clones and cm and k in clones:
            # C-LPAD-LEAFDN-SEAT-MISS-C085: K__rs<n> is a register copy the kit's relay_split row makes (rs_split_all) at place, not an RTL
            # name; it seats exactly when its flop K does (and the row names exactly this clone)
            sub = judge({cm.group(1): v}, text, ist_buses, modules)[cm.group(1)]
            out[k] = "OK-CLONE" if sub in ("OK", "OK-CNT") else sub
            continue
        c = re.split(r"[./]", k, maxsplit=1)
        base = re.sub(r"\[\d+\]", "", c[0])
        rest = c[1] if len(c) > 1 else ""
        if base not in inst and base not in ident:
            base = krd_alias(base, ident) or base
        tw = twin[k.replace("/", ".")]
        if len(tw) > 1 and any(relay_sites[t] != v for t in tw):
            out[k] = "CONFLICT"
            continue
        if base in inst:
            mod, par = inst[base]
            if not rest or mod not in PRIM:
                # an instance of another module: read that module's definition when the RTL dir has it (C-RELAY-SEAT-KEYMISS 11-27, UNKNOWN fails)
                out[k] = "OK" if not rest else ("OK" if modules and child_ok(mod, rest, modules) else "UNKNOWN")
                continue
            ok = reg_ok(mod, par, rest.replace("/", "."))
            out[k] = "UNKNOWN" if ok is None else ("OK-CNT" if ok == "CNT" else ("OK" if ok else "DEAD-REG"))
        elif base in ident:
            out[k] = "UNKNOWN"
        elif KITPASS.match(base):
            # C-RELAY-SEAT-KEYMISS 11-27: once the text holds u_y_ relays (the relay pass ran), a u_y_ key with no such identifier seats nothing (hub_Eo astk_EN/ES)
            out[k] = "DEAD-INST" if base.startswith("u_y_") and has_y else "UNKNOWN"
        elif ist_buses is not None and IST.match(base):
            m = IST.match(base)
            out[k] = "UNKNOWN" if int(m.group(2)) < ist_buses.get(m.group(1), 0) else "DEAD-INST"
        else:
            d = DERIVED.sub("", base)
            out[k] = "UNKNOWN" if d != base and (d in inst or d in ident) else "DEAD-INST"
    return out


def _bound_file(rtl, tn):
    rtl = Path(rtl)
    for n in (f"{tn}_part.sv", f"{tn}_bound.sv", f"{tn}.sv"):
        if (rtl / n).is_file():
            return rtl / n
    hits = sorted(rtl.glob(f"*p_{tn}.sv"))
    return hits[0] if len(hits) == 1 else None


def group(keys):
    return Counter(re.sub(r"_\d+(?=[./])", "_#", re.sub(r"\[\d+\]", "[]", k)) for k in keys)


def hint(keys, text):
    """strap banks now fed by the buses the dead u_pd<D>_<bus>_<bit> chains carried: {bus: [bank]}"""
    buses = {m.group(1) for m in (re.match(r"u_pd\d+_(.+?)_\d+[./]", k) for k in keys) if m}
    out = {}
    for m in re.finditer(r"(?m)^\s*ot_dp_dly\w*\s+#\(([^;]*?)\)\s+(u_r8b_\w+)\s*\((.*)$", text):
        d = re.search(r"\.d\(([^)]*\)?)", m.group(3))
        for b in buses:
            if d and re.search(rf"\b{re.escape(b)}_q\b", d.group(1)):
                out.setdefault(b, []).append(m.group(2))
    return out


def ist_buses(t):
    """{bus: stations} of the type's internal_stations (conn bus:<name>)"""
    out = {}
    for e in t.get("internal_stations") or []:
        c = str(e.get("conn", ""))
        if c.startswith("bus:"):
            out[c[4:]] = max(out.get(c[4:], 0), len(e.get("regs_um") or []))
    return out


def kit_sites(kit):
    """relay_sites of a generated kit, read from the rs_place_all dict of istations.tcl -> {key: [x, y]}"""
    out = {}
    for n in ("istations.tcl", "istations_post.tcl"):
        f = Path(kit) / n
        if f.is_file():
            for ln in f.read_text(errors="replace").splitlines():
                if ln.startswith("rs_place_all "):
                    for k, x, y in re.findall(r"\{([^{}]+)\} \{(-?[\d.e+]+) (-?[\d.e+]+)\}", ln):
                        out[k] = [float(x), float(y)]
            # C-RELAY-SEAT-KEYMISS (11-27): relay_rank_sites seats are rs_rank_line calls, not rs_place_all keys; the lint ignored them
            for m in re.finditer(r"(?m)^\s*rs_rank_line\s+\{([^{}]*)\}\s+(-?[\d.e+]+)\s+(-?[\d.e+]+)", f.read_text(errors="replace")):
                alts = m.group(1).split()
                if alts:
                    out[alts[0]] = [float(m.group(2)), float(m.group(3))]
    return out


def kit_scan(kit):
    """scan record of one generated kit (its own *_bound.sv / <type>.sv), or None"""
    kit = Path(kit)
    f = next(iter(sorted((kit / "rtl").glob("*_bound.sv"))), None) or next((p for p in sorted((kit / "rtl").glob("*.sv")) if p.stem == kit.name), None)
    rs = kit_sites(kit)
    if not rs or f is None:
        return None
    text = f.read_text(errors="replace")
    v = judge(rs, text, modules=module_index(kit / "rtl"), clones=kit_clones(kit))
    dead = [k for k, x in v.items() if x in ("DEAD-INST", "DEAD-REG")]
    return {"n": len(rs), "counts": dict(Counter(v.values())), "dead": dict(group(dead)),
            "conflict": dict(group([k for k, x in v.items() if x == "CONFLICT"])), "hint": hint(dead, text), "keys": v}


def kit_lines(kit):
    """loud lines of a kit read: [] when every seat key has a register"""
    r = kit_scan(kit)
    if not r or not any(x in FAILING for x in r["keys"].values()):
        return []
    n = sum(x in DEAD for x in r["keys"].values())
    unk = sorted(k for k, x in r["keys"].items() if x == "UNKNOWN")
    grp = Counter({**r["dead"], **r["conflict"]}).most_common(3)
    txt = (f"SEAT-MISS WARN {n} of {r['n']} plan relay_sites keys seat nothing in this kit's RTL ("
           + ", ".join(f"{g} x{c}" for g, c in grp) + ")" + ("; moved to " + ", ".join(sorted({b for x in r["hint"].values() for b in x})[:4]) if r["hint"] else ""))
    if unk:      # UNKNOWN is a failing verdict (11-27): the key could not be judged against the kit's own RTL
        txt += f"; {len(unk)} UNKNOWN key(s) not judged (UNKNOWN fails; first: {', '.join(unk[:3])})"
    return [txt]


def scan(plan_raw, rtl, types=None, modules=None):
    """{type: {"n", "counts", "dead": {group: n}, "conflict": {group: n}, "hint", "keys": {key: verdict}}} for types with relay_sites + a bound file.
    modules: child module bodies (default: source_modules(<rtl>/..) for a bind OUT/rtl, else the RTL dir's own modules)"""
    if modules is None:
        modules = source_modules(Path(rtl).parent) or module_index(rtl)
    out = {}
    for tn, t in sorted((plan_raw.get("partition_types") or {}).items()):
        if not isinstance(t, dict) or (types and tn not in types):
            continue
        rs = t.get("relay_sites") or {}
        f = _bound_file(rtl, tn)
        if not rs or f is None:
            continue
        text = f.read_text(errors="replace")
        if isinstance(modules, SourceModules):
            modules.type_macros = type_hard_cores(t)
        v = judge(rs, text, ist_buses(t), modules, clones=plan_clones(t))
        dead = [k for k, x in v.items() if x in ("DEAD-INST", "DEAD-REG")]
        out[tn] = {"n": len(rs), "counts": dict(Counter(v.values())), "dead": dict(group(dead)),
                   "conflict": dict(group([k for k, x in v.items() if x == "CONFLICT"])), "hint": hint(dead, text), "keys": v}
    return out


def findings(plan_raw, rtl, baseline_raw=None, own_bind=True, max_list=3, modules=None):
    """WARN SEATMATCH lines of a whole plan against one bind's RTL (REPORT-ONLY, FABLE-RC-QC / COORD 11-24: no FAIL until the re-keys land).
    Rows the baseline plan lacks are named NEW when the RTL is the bind of THIS plan (own_bind)."""
    lines = []
    base_t = (baseline_raw or {}).get("partition_types") or {}
    for tn, r in scan(plan_raw, rtl, modules=modules).items():
        unk = [k for k, x in r["keys"].items() if x == "UNKNOWN"]
        if unk:      # UNKNOWN is a failing verdict at the KIT read (kit_lines); on the bind RTL, which precedes the kit relay passes, it is listed, never silent
            lines.append(f"WARN SEATMATCH-UNKNOWN {tn}: {len(unk)} of {r['n']} relay_sites keys not judged on the bound RTL (first: {unk[0]}); "
                         f"the kit read (kit_gen_lint seat_miss) FAILS on any key still UNKNOWN in the kit's own RTL")
        bad = {k for k, x in r["keys"].items() if x in DEAD}
        if not bad:
            continue
        brs = (base_t.get(tn) or {}).get("relay_sites") or {}
        fresh = sorted(k for k in bad if k not in brs) if baseline_raw is not None and own_bind else []
        n = Counter({**r["dead"], **r["conflict"]}).most_common(max_list)
        txt = (f"WARN SEATMATCH {tn}: {len(bad)} of {r['n']} relay_sites keys seat nothing on the bound RTL ("
               + ", ".join(f"{g} x{c}" for g, c in n) + ")")
        if r["hint"]:
            txt += "; moved to " + ", ".join(f"{b}->{'/'.join(sorted(set(x))[:3])}" for b, x in sorted(r["hint"].items()))
        txt += (f"; {len(fresh)} NEW against the baseline (e.g. {fresh[0]})" if fresh else "")
        lines.append(txt + "; re-key or drop (seat_match.py prune, strap_bank_seats.py)")
    return lines


def main(a):
    if a[:1] == ["--kit"]:
        r = kit_scan(a[1])
        print(json.dumps({k: v for k, v in (r or {}).items() if k != "keys"}))
        for ln in kit_lines(a[1]):
            print(ln)
        return 0
    if a[:1] == ["prune"]:
        plan, rtl, out, led = a[1:5]
        types = set(a[a.index("--types") + 1].split(",")) if "--types" in a else None
        raw = json.loads(Path(plan).read_text())
        rec = {}
        for tn, r in scan(raw, rtl, types).items():
            drop = {k: x for k, x in r["keys"].items() if x in ("DEAD-INST", "DEAD-REG")}
            if drop:
                rs = raw["partition_types"][tn]["relay_sites"]
                rec[tn] = {k: {"verdict": x, "site": rs.pop(k)} for k, x in drop.items()}
        from type_relay_seat_io import style_of
        Path(out).write_text(style_of(Path(plan).read_bytes())(raw))
        Path(led).write_text(json.dumps({"tool": "seat_match prune", "plan": str(plan), "bind_rtl": str(rtl), "dropped": rec}, indent=1))
        print(f"seat_match prune: {sum(len(v) for v in rec.values())} dead rows dropped in {len(rec)} type(s)")
        return 0
    types = set(a[a.index("--types") + 1].split(",")) if "--types" in a else None
    r = scan(json.loads(Path(a[0]).read_text()), a[1], types)
    if "--json" in a:
        Path(a[a.index("--json") + 1]).write_text(json.dumps(r))
    n = 0
    for tn, x in r.items():
        bad = sum(v in DEAD for v in x["keys"].values())
        n += bad > 0
        print(f"SEATMATCH {tn} keys {x['n']} {x['counts']}" + (f" dead {x['dead']} {x['hint']}" if bad else ""))
    print(f"SEATMATCH types {len(r)} with dead or conflicting keys {n}")
    return 1 if n and "--fail" in a else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
