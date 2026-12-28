"""bind_verify: independent proof that the bound die keeps the as-built connectivity (tools/die_plan/bind.py verify).

The generated RTL (DIR/bind.f: leaf interface files + bind_cells.sv + the partition modules + the bound top) is
elaborated again by Yosys, the partition modules dissolved, and every leaf input bit traced to its logical source with
the inserted cells as transport (ot_dp_st boundary flops / stations, ot_dp_dly kept stages), ot_dp_or as a reducer and
ot_reset_sync as the partition reset (the bind's own synchroniser; an as-built leaf ot_reset_sync the bind kept -- a
bind_names.json path -- stays a leaf, its outputs are compared as pins: DIE-S81-30 10-29).  Each as-built leaf input bit (DIR/bind_sinks.json) must see:
  * the same driver pin (as-built path.port[bit]) -- intra-partition with the same stage count, crossing with 2;
    with asbuilt kit_source_station_pricing on, a crossing's bound count is credited with the source-kit stations
    the bind priced but left to the source kit (KitSourceCredit; LATCHECK-1's station source);
  * a fault-OR with the same set of source pins;
  * the partition clock of the same domain / the partition's synchronised reset.
Sinks or sources inside a dissolved parent's glue are counted (not matched by name: Yosys renames glue cells).
Writes DIR/verify_report.json; exit 0 only with 0 mismatches, 0 unbound, 0 tied, 0 undriven, 0 multiply-driven.
Exit 1 = FAIL; 2 = refused, nothing verified; 3 = PASS_PREDICTED_CREDIT (matches only with kit stations predicted from
the plan).
Verilator lint of the bound top runs when a Verilator is found ($OT_BIND_VERILATOR or the opentallas 5.050 install).
"""
import hashlib
import json
import re
import os
import shutil
import subprocess
from pathlib import Path
from types import SimpleNamespace

import bind_elab as E
from bind import Binder, Graph, Rules, _tmap, load_plan, sv_id  # noqa: F401

VERIFY_RULES = {
    "transport": [
        {"module": "ot_dp_st", "map": {"q": "d", "eq": "ea"}, "drop_in": ["clk", "rst_n"], "stages": 1},
        {"module": "ot_dp_dly", "map": {"q": "d"}, "drop_in": ["clk"], "stages": 1, "stages_param": "D"},
        {"module": "ot_dp_dly_keep", "map": {"q": "d"}, "drop_in": ["clk"], "stages": 1, "stages_param": "D"},
        {"module": "ot_dp_dly_cnt", "map": {"q": "d"}, "drop_in": ["clk", "strap_cnt"],
         "stages": 0, "stages_port": "strap_cnt"},
        {"module": "ot_dp_dly_ram_cnt", "map": {"q": "d"}, "drop_in": ["clk", "strap_cnt"],      # PAD-RING 12-25: 4 + strap
         "stages": 4, "stages_port": "strap_cnt", "stages_add": 4},
        {"module": "ot_dp_rsync", "map": {"q": "a"}, "drop_in": ["clk"], "stages": 2, "stages_param": "S"},
        {"module": "ot_dp_rrelay", "map": {"q": "d"}, "drop_in": ["clk"], "stages": 1},
        # KV-D23-REACH reset spine relay copy (reset_replicate form rsync): D stages after the synchroniser, traced through d
        {"module": "ot_dp_rtail", "map": {"q": "d"}, "drop_in": ["clk", "a"], "stages": 1, "stages_param": "D"},
        # CLK form #7 lockup relay: posedge state + negedge re-launch = still ONE cycle
        {"module": "ot_dp_rrelay_nl", "map": {"q": "d"}, "drop_in": ["clk"], "stages": 1},
        # TYPE-SAFE-1 11-06 ft hop lockup latch (bind.ft_hop_lockup): transparent-low after a station flop = 0 cycles
        {"module": "ot_dp_lk", "map": {"q": "d"}, "drop_in": ["clk"], "stages": 0},
        # HOLDFORM-1 hold pad (gen_rtl.ot_dp_hd: N kept HB4 per bit): a wire, 0 cycles
        {"module": "ot_dp_hd", "map": {"y": "a"}, "drop_in": [], "stages": 0},
        # decision 13c consumer-tap relay: reset traced through d; the START (run) leg is checked by the lockstep tests
        {"module": "ot_dp_rgate", "map": {"q": "d"}, "drop_in": ["clk", "run"], "stages": 1},
        # pair_cdc rows: the cell takes the place of an ot_dp_dly, same name, ports and nominal depth D
        {"module": "ot_pair_strobe_rx", "map": {"q": "d"}, "drop_in": ["clk"], "stages": 1, "stages_param": "D"},
        {"module": "ot_pair_rst_rx", "map": {"q": "d"}, "drop_in": ["clk"], "stages": 1, "stages_param": "D"},
    ],
    "reducers": [{"module": "ot_dp_or", "out": "y"}, {"module": "ot_dp_and", "out": "y", "op": "and"}],
    "sources": [{"module": "ot_reset_sync|ot_dp_rsync_s[23]", "kind": "reset", "outputs": {"sync_rst_n": "low"},
                 "drop_in": ["clk", "async_rst_n"]}],
}


def verilator():
    for c in (os.environ.get("OT_BIND_VERILATOR"), str(Path.home() / ".local/opentallas-tools/verilator-5.050/bin/verilator"),
              shutil.which("verilator")):
        if c and Path(c).exists():
            return c
    return None


def lint(out, top, files, defines=(), waive=(), incs=()):
    v = verilator()
    if not v:
        return dict(ran=False, reason="no verilator")
    cmd = [v, "--lint-only", "-Wno-fatal", "-Wno-DECLFILENAME", "-Wno-UNUSEDSIGNAL", "-Wno-PINCONNECTEMPTY",
           "--top-module", top] + [f"+define+{d}" for d in defines] + \
        sorted({f"-I{Path(f).parent}" for f in list(files) + list(incs)}) + [str(f) for f in files]
    (Path(out) / "verilator_lint.f").write_text("\n".join(cmd[1:]) + "\n")
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=out)
    errs = [ln for ln in r.stderr.splitlines() if ln.startswith("%Error") and not ln.startswith("%Error: Exiting")]
    waived = [ln for ln in errs if any(re.search(w["rx"], ln) for w in waive)]
    errs = [ln for ln in errs if ln not in waived]
    warns = [ln for ln in r.stderr.splitlines() if ln.startswith("%Warning")]
    (Path(out) / "verilator_lint.log").write_text(r.stderr)
    return dict(ran=True, rc=r.returncode, errors=len(errs), warnings=len(warns), first_errors=errs[:20],
                waived=waived, waivers=list(waive))


DEFINE_RE = re.compile(r"^[ \t]*`define\s+\w+(?:\([^)\n]*\))?((?:[^\n]*\\\n)*[^\n]*)", re.M)
MACRO_DEF = re.compile(r"^[ \t]*`define\s+([A-Za-z_]\w*)", re.M)
MACRO_USE = re.compile(r"`([A-Za-z_]\w*)")
DIRECTIVES = {"define", "undef", "undefineall", "ifdef", "ifndef", "elsif", "else", "endif", "include", "timescale",
              "default_nettype", "resetall", "celldefine", "endcelldefine", "line", "pragma", "begin_keywords",
              "end_keywords", "unconnected_drive", "nounconnected_drive", "__FILE__", "__LINE__", "protect",
              "endprotect", "verilator_config", "systemc_header", "systemc_interface", "systemc_imp_header",
              "systemc_implementation", "systemc_ctor", "systemc_dtor"}
BIND_CELLS = {"ot_dp_st", "ot_dp_dly", "ot_dp_dly_keep", "ot_dp_or", "ot_dp_and", "ot_dp_rsync", "ot_reset_sync", "ot_dp_rrelay", "ot_dp_rrelay_nl", "ot_dp_rgate",
              "ot_dp_rsync_s2", "ot_dp_rsync_s3", "ot_dp_lockq", "ot_dp_rtail", "ot_dp_hd"}


def declared_missing(ab0, base):
    """DIE-S81-32/BIND 10-29 (S81 verify256 lint FAIL: 1,769 MODMISSING in 156 of 363 split runs): the as-built
    manifest DECLARES the exact source of every macro view / out-of-tree leaf (netlist, files, prefer: e.g.
    physical/asap7_memory_macros_v2/ot_rom_4096x72_m8/ot_rom_4096x72_m8_bb.v, the p192 r2c2 SRAM views,
    physical/rom_host_ingest/rtl/dsfd_host.sv).  E.module_index skips an unreadable declared file silently, so a
    verify run from a checkout without them (a sparse worktree: tools/ rtl/ physical/die_plan/<die>/ only) lost
    the declared view and the closure fell through to rtl/ (ambiguous p192/p192bs wrappers -> missing) or to
    nothing.  -> the declared paths that do not exist under base; a non-empty list stops the verify (no silent
    fallback to a different definition)."""
    out = []
    for k in ("netlist", "files", "prefer"):
        for f in ab0.get(k, []) or []:
            q = Path(f) if Path(f).is_absolute() else Path(base) / f
            if not q.exists() and f not in out:
                out.append(f)
    return out


def require_declared(ab0, base):
    miss = declared_missing(ab0, base)
    if miss:
        raise ValueError(f"bind verify: {len(miss)} as-built manifest source(s) absent under {base} (sparse checkout "
                         f"too narrow?): " + ", ".join(miss[:8]) + (" ..." if len(miss) > 8 else ""))


class LintSources:
    """DIE-S81-30 10-29 (COORD ruling S81 bind6 VERIFY FAIL (2): 5,071 lint MODMISSING): the module index the lint
    closure descends.  The as-built manifest index (rtl_roots + files) alone missed every child defined outside it
    (E.instantiated keeps only indexed names, so they vanished without a closure_missing entry): modules of multi-module
    files (ot_meso_ring in ot_meso_fifo.sv, ot_s81sl_ve_qmul/qadd/kand in eng/ot_s81sl_ve_fp.sv), the bind's own
    generated native glue (OUT/native_glue/*.sv), hard macros reached through a `define (ot_rom_4096x72_m8 in
    ot_s81sl_xs4.sv) and imported packages.  Index = every module DEFINITION scanned in (precedence, first wins):
      1. the manifest index (unchanged picks: a die whose old closure was complete gets the same files),
      2. the bind's extra library + its generated non-partition RTL (native glue),
      3. hard-macro views (bind.macro_views: black box, else model; never descended),
      4. the repo rtl/ tree (one non-sim definition, or a preferred one; several -> missing, never a silent pick).
    Instantiations are read from the needed module bodies AND from the file's `define bodies."""

    def __init__(self, ab0, base, rep, idx, prefer):
        import bind as B
        require_declared(ab0, base)
        self.base, self.prefer = Path(base), list(prefer)
        self.idx = {k: list(v) for k, v in idx.items()}
        own = [f for f in list(rep.get("extra_lib", [])) + list(rep.get("files", []))
               if Path(f).name != "bind_cells.sv" and not f.endswith("_bound_top.sv")]
        parts = {f for f in own if f in rep.get("files", []) and "native_glue" not in Path(f).parts}
        own_idx = E.module_index([], [f for f in own if f not in parts], base)
        self.added = {}
        for m, fs in own_idx.items():
            if m not in self.idx:
                self.idx[m], self.added[m] = list(fs), "bind"
        for m, d in B.macro_views(base).items():
            if m not in self.idx:
                bb, mdl = Path(d) / f"{m}_bb.v", Path(d) / f"{m}.v"
                f = bb if bb.is_file() else mdl if mdl.is_file() else None
                if f is not None:
                    self.idx[m], self.added[m] = [str(f)], "macro"
        rtl_all = self.base / "rtl"
        self.wide = E.module_index([str(rtl_all)], [], base) if rtl_all.is_dir() else {}
        self.roots = list(ab0.get("rtl_roots", ["rtl"])) or ["rtl"]
        self.defines = [str(d).split("=")[0] for d in ab0.get("defines", [])]
        self.ambiguous = {}
        self.picks, self.conflicts, self.moved, self._dparams = {}, {}, {}, {}
        # caches (one closure per partition module: ~360 on S81): stripped text, module bodies, prefer-file definitions
        self._txt, self._body, self._pdefs, self._uses, self._pdir = {}, {}, {}, {}, {}
        for q in self.prefer:
            if Path(q).is_file():
                self._pdefs[q] = {m.group(1) for m in E.MOD_RE.finditer(self.text(q))}

    def text(self, f):
        if f not in self._txt:
            self._txt[f] = E._strip(Path(f).read_text(errors="replace"))
        return self._txt[f]

    def body(self, f, n):
        """E.module_body on the cached stripped text"""
        k = (f, n)
        if k not in self._body:
            m = re.search(r"^\s*(?:\(\*[^\n]*?\*\)\s*)?module\s+" + re.escape(n) + r"\b(.*?)\bendmodule\b", self.text(f),
                          re.S | re.M)
            self._body[k] = m.group(1) if m else ""
        return self._body[k]

    def _prefer_for(self, n):
        """the prefer entries E.pick can use for n (same order): directories, and files that define n"""
        return [q for q in self.prefer if q not in self._pdefs and not Path(q).is_file() or n in self._pdefs.get(q, ())]

    def packages(self, files):
        """bind.kit_packages with cached reads: the packages the files reference (pkg::), transitively, users last;
        a package beside its users first, else the RTL roots."""
        import bind as B

        def uses(f):
            if f not in self._uses:
                self._uses[f] = sorted(set(B.PKG_USE.findall(self.text(f))))
            return self._uses[f]

        def pdir(d):
            if d not in self._pdir:
                self._pdir[d] = B._pkg_index([d], self.base, recurse=False)
            return self._pdir[d]
        pidx = {}
        for d in sorted({str(Path(f).resolve().parent) for f in files}, reverse=True):
            pidx.update(pdir(d))
        want = {u for f in files for u in uses(f) if "pkg" in u.lower()}
        if want - set(pidx):
            key = (tuple(self.roots), str(self.base))
            if key not in B._PKG_CACHE:
                B._PKG_CACHE[key] = B._pkg_index(self.roots, self.base)
            pidx = {**B._PKG_CACHE[key], **pidx}
        order, seen = [], set()

        def need(f):
            for u in uses(f):
                if u in pidx and u not in seen:
                    seen.add(u)
                    need(pidx[u])
                    order.append(str(Path(pidx[u])))
        for f in files:
            need(f)
        return order

    def _cands(self, n):
        if n in self.idx:
            return self.idx[n]
        c = [f for f in self.wide.get(n, []) if not re.search(r"_sim\.s?v$", f)] or self.wide.get(n, [])
        if len(c) > 1 and not any(Path(f).resolve() == Path(q).resolve() for f in c for q in self.prefer):
            self.ambiguous[n] = c
            return []
        if c:
            self.added.setdefault(n, "rtl")
        return c

    def _define_index(self):
        """{macro: [file, ...]} of every `define in the indexed + rtl/ sources (built once, on first need)"""
        if getattr(self, "_didx", None) is None:
            self._didx = {}
            for f in sorted({f for fs in list(self.idx.values()) + list(self.wide.values()) for f in fs}):
                try:
                    raw = Path(f).read_text(errors="replace")
                except OSError:
                    continue
                if "`define" in raw:
                    for d in MACRO_DEF.finditer(self.text(f)):
                        self._didx.setdefault(d.group(1), []).append(f)
        return self._didx

    def providers(self, files, have):
        """files that `define a macro the closure files use but none of them defines (e.g. `SELT_OB of
        ot_s81pa_ctl.sv lives in ot_s81ph_sel_tile.sv): exactly one defining file, else left unresolved"""
        used, defined = set(), set()
        for f in files:
            tx = self.text(f)
            used |= set(MACRO_USE.findall(tx))
            defined |= {d.group(1) for d in MACRO_DEF.finditer(tx)}
        need = used - defined - DIRECTIVES - set(self.defines)
        out = []
        for m in sorted(need):
            c = [f for f in self._define_index().get(m, []) if f not in have]
            if len(c) == 1 and c[0] not in out:
                out.append(c[0])
            elif len(c) > 1:
                self.ambiguous.setdefault("`" + m, c)
        return out

    def closure(self, names):
        """E.closure over this index: -> (files incl. their packages and macro providers first, missing).
        self.picks / self.conflicts / self.moved describe the last call (see _closure)."""
        files, missing, prov = self._closure(names, [])
        while True:
            new = self.providers(files, set(files) | set(prov))
            if not new:
                break
            prov += new
            # a provider file is read whole: its modules' children are needed too
            files, missing, _ = self._closure(names, prov)
        # a closure file that `defines a macro another closure file uses goes before them (ot_s81ph_sel_tile.sv
        # `SELT_* used by ot_s81ph_hq_tile.sv): Verilator sees a `define only after it is read
        body = [f for f in files if f not in prov]
        defs = {f: {d.group(1) for d in MACRO_DEF.finditer(self.text(f))} for f in body}
        uses = {f: set(MACRO_USE.findall(self.text(f))) for f in body}
        early = [f for f in body if any(defs[f] & uses[g] for g in body if g != f)]
        prov = prov + early
        pkgs = self.packages(prov + body)
        return [p for p in pkgs if p not in prov and p not in body] + prov + [f for f in body if f not in prov], missing

    def declared_params(self, f, n):
        k = (f, n)
        if k not in self._dparams:
            import bind as B
            self._dparams[k] = B._declared_params(f, n)
        return self._dparams[k]

    def _param_compatible(self, n, cands, prefer, need):
        """QC-VERIFY-GAPS (the bind kit closure's KITPARAM rule, bind.kit_closure, applied to the lint closure; QC s26
        verify lint: ot_qwen_rom_tile_nk sets .IRCK/.NKP/.LQR on ot_qwen_rom_tile_w12 but the lint read the rtl/hdc
        copy that declares none of them, 64 PINNOTFOUND): when several definitions of n exist (index + preferred
        files) and some do not declare every parameter the picked instantiating bodies set by name, only the
        compatible ones stay candidates and the incompatible preferred files lose their preference for n.  A pick that
        is compatible, or with no compatible alternative, is unchanged.  -> (cands, prefer)"""
        nc = list(dict.fromkeys(list(cands) + [q for q in prefer if n in self._pdefs.get(q, ())]))
        if len({str(Path(c).resolve()) for c in nc}) < 2:
            return cands, prefer
        ok = [c for c in nc if need <= self.declared_params(c, n)]
        if not ok or len(ok) == len(nc):
            return cands, prefer
        bad = {str(Path(c).resolve()) for c in nc if c not in ok}
        self.moved[n] = sorted(need)
        return ok, [q for q in prefer if str(Path(q).resolve()) not in bad]

    def _closure(self, names, extra_files):
        """closure passes until the picks are stable: a pass whose pick a later-scanned instantiator cannot serve is
        repeated with every PICKED instantiator's named parameters known up front (the result must not depend on scan
        order); at most 4 passes, the last one's conflicts stand"""
        files, missing, prov = self._closure_pass(names, extra_files, None)
        for _ in range(3):
            if not self.conflicts:
                break
            prev = dict(self.picks)
            files, missing, prov = self._closure_pass(names, extra_files, self._picked_need())
            if self.picks == prev:
                break
        return files, missing, prov

    def _picked_need(self):
        """{module: parameter names set by name in the PICKED definitions that instantiate it}: a sibling module of a
        picked file whose own pick is another file is not elaborated (the split run reads one definition per module)"""
        need = {}
        for c, by in self._need_src.items():
            for (f, owner), ps in by.items():
                if owner is None or self.picks.get(owner, f) == f:
                    need.setdefault(c, set()).update(ps)
        return need

    def _closure_pass(self, names, extra_files, seed):
        import bind as B
        known = set(self.idx) | set(self.wide)
        seen, files, missing = set(), [], set()
        self.picks, self.conflicts, self.moved = {}, {}, {}
        # module -> parameter names the picked instantiating bodies set by name (seeded: from the previous pass)
        need = {k: set(v) for k, v in (seed or {}).items()}
        self._need_src = src = {}         # module -> {(file, instantiating module): parameter names}

        def found(body, f, owner, picked):
            got = E.instantiated(body, known)
            for c, ps in B._named_param_overrides(body, got).items():
                src.setdefault(c, {}).setdefault((f, owner), set()).update(ps)
                if picked and seed is None:
                    need.setdefault(c, set()).update(ps)
            return sorted(got)
        todo = list(names)
        for f in extra_files:
            for m in E.MOD_RE.finditer(self.text(f)):
                todo += found(self.body(f, m.group(1)), f, None, True)
        while todo:
            n = todo.pop()
            if n in seen:
                continue
            seen.add(n)
            cands, pref = self._cands(n), self._prefer_for(n)
            if need.get(n):
                cands, pref = self._param_compatible(n, cands, pref, need[n])
            f, _ = E.pick({n: cands}, n, pref)
            if f is None:
                missing.add(n)
                continue
            self.picks[n] = f
            if self.added.get(n) == "macro":
                if f not in files:
                    files.append(f)
                continue
            if f not in files:
                files.append(f)
                txt = self.text(f)
                for m in E.MOD_RE.finditer(txt):
                    todo += found(self.body(f, m.group(1)), f, m.group(1), False)
                for d in DEFINE_RE.finditer(txt):          # a macro body names its module bare: `define ROM ot_rom_x
                    todo += sorted({w for w in re.findall(r"[A-Za-z_]\w*", d.group(1)) if w in known})
            todo += found(self.body(f, n), f, n, True)
        # a picked definition that does not declare a parameter a picked instantiator sets by name: one lint run
        # cannot hold both (two leaves needing two definitions of one name) -> lint_split splits the run
        for c, ps in self._picked_need().items():
            p = self.picks.get(c)
            if p is not None and self.added.get(c) != "macro" and not ps <= self.declared_params(p, c):
                self.conflicts[c] = ps - self.declared_params(p, c)
        return files, sorted(missing), list(extra_files)

    def leaf_groups(self, leafm):
        """Leaf masters of one partition split into groups whose closures agree on every module definition (greedy,
        sorted): one group when the partition closure has no definition conflict.  A leaf whose own closure conflicts
        stays a group of its own (its errors stay visible)."""
        picks = {}
        for m in leafm:
            self.closure([m])
            picks[m] = dict(self.picks)
        groups = []
        for m in sorted(leafm):
            g = next((g for g in groups if all(picks[x].get(k, f) == f for x in g for k, f in picks[m].items())), None)
            if g is None:
                groups.append([m])
            else:
                g.append(m)
        return groups


def declared_constant(want, got):
    """a bound constant that the bind declared: a strap (partition parameter) or a literal (proven-dead input /
    internal primitive literal), with the as-built value; any other constant on a leaf input is TIED"""
    return bool(want) and got[0] == "tied" and want[0] in ("strap", "literal") and want[1] == got[1]


def split_leaves(t, mods, idx):
    """the leaf masters a partition module file instantiates (u_<n>), plus the bind's own native glue cells (g_<n>)"""
    leafm = set(re.findall(r"^\s+(?:\(\*[^\n]*?\*\)\s*)*(\w+)\s+(?:#\(.*?\)\s+)?u_\w+\s*\(", t, re.M))
    if isinstance(idx, LintSources):
        leafm |= {m for m in E.instantiated(E._strip(t), idx.idx) if idx.added.get(m) == "bind"}
    return sorted(leafm - set(mods) - BIND_CELLS)


def split_stub_text(text):
    """{module: its interface stub text} of an E.lib_stubs file (one `module ... endmodule` block each)"""
    return {m.group(1): m.group(0) + "\n" for m in
            re.finditer(r"^[ \t]*module\s+([A-Za-z_]\w*)\b.*?^[ \t]*endmodule\b", text, re.S | re.M)}


def dedup_by_pick(files, d, picks):
    """bind.kit_strip_dups for one split lint run (QC cbx_q10: the NK group's closure reads nk_vr7n
    ot_qwen_rom_tile_w12_land32.sv for ot_qwen_rom_tile_w12 AND rtl/hdc ot_qwen_rom_tile_w12.sv for a sibling module,
    so two files define ot_qwen_rom_tile_w12 and Verilator keeps the first): every module defined by several run files
    keeps the definition the closure picked (else the first); each other file is read as a copy with that module
    removed (original unchanged; copies named by list position, two picked files may share a basename).
    -> (files, the originals of the copies: their directories stay include dirs)"""
    defs = {}
    for f in files:
        for m in E.MOD_RE.finditer(E._strip(Path(f).read_text(errors="replace"))):
            defs.setdefault(m.group(1), [])
            if f not in defs[m.group(1)]:
                defs[m.group(1)].append(f)
    if all(len(v) < 2 for v in defs.values()):
        return list(files), []
    dd = Path(d) / "dedup"
    dd.mkdir(parents=True, exist_ok=True)
    out, orig = [], []
    for i, f in enumerate(files):
        keep = {m: next((x for x in fs if m in picks and Path(x).resolve() == Path(picks[m]).resolve()), fs[0])
                for m, fs in defs.items() if f in fs and len(fs) > 1}
        if all(k == f for k in keep.values()):
            out.append(f)
            continue
        new = Path(f).read_text(errors="replace")
        for m in sorted(k for k, v in keep.items() if v != f):     # the bind.kit_strip_dups module cut
            new, n = re.subn(r"^[ \t]*(?:\(\*[^\n]*?\*\)\s*)?module\s+" + re.escape(m) + r"\b.*?^[ \t]*endmodule\b[^\n]*\n?",
                             "", new, count=1, flags=re.S | re.M)
            if n != 1:
                raise RuntimeError(f"lint dedup: cannot strip duplicate module {m} from {f}")
        sub = dd / f"{i:03d}"
        sub.mkdir(exist_ok=True)
        c = sub / Path(f).name
        c.write_text(new)
        out.append(str(c))
        orig.append(str(f))
    return out, orig


def lint_split(out, top, F, G, gen_rtl, idx, prefer, rs, lib, ab0):
    """asbuilt.lint_split: a die too large for one Verilator run is linted in pieces that together cover it:
    the bound top + every partition module against leaf INTERFACE stubs, then each partition module with the real
    RTL closure of its own leaves (one run per partition module, jobs in parallel)."""
    from concurrent.futures import ThreadPoolExecutor
    defines, waive = ab0.get("defines", []), ab0.get("lint_waive", [])
    ldir = Path(out) / "lint"
    ldir.mkdir(exist_ok=True)
    stubs = E.lib_stubs(lib, ldir / "leaf_stubs.sv")
    runs = {"top": [stubs, str(rs)] + gen_rtl}
    cells = [f for f in gen_rtl if Path(f).name == "bind_cells.sv"]
    byfile, tops, stubbed, incs_of = {}, {}, set(), {}
    for f in gen_rtl:
        if f.endswith("_bound_top.sv") or f in cells:
            continue
        t = Path(f).read_text(errors="replace")
        mods = re.findall(r"^module\s+(\w+)", t, re.M)
        leafm = split_leaves(t, mods, idx)
        cl, _ = idx.closure(leafm) if isinstance(idx, LintSources) else E.closure(leafm, idx, prefer)
        groups = idx.leaf_groups(leafm) if isinstance(idx, LintSources) and idx.conflicts and len(leafm) > 1 else [leafm]
        for m in mods:
            byfile[m] = [f] + cells + [str(rs)] + cl
        if len(groups) > 1 and len(mods) == 1:
            # QC-VERIFY-GAPS (QC cbx_q10: NK + NL tiles need two different ot_qwen_rom_tile_w12 definitions, which one
            # Verilator run cannot hold): one run per leaf group, each with the real closure of its own leaves and
            # the interface stubs of the partition's other leaves; together the runs cover every leaf once
            other = split_stub_text(Path(stubs).read_text(errors="replace"))
            m = mods[0]
            # a leaf with no interface stub (a bind cell such as ot_dp_lk, read by every run via bind_cells.sv) is
            # linted in every group's run; only stubbed leaves outside the group become stubs
            shared = sorted(x for x in leafm if x not in other)
            groups = [g for g in ([x for x in g if x in other] for g in groups) if g]
            if len(groups) > 1:
                for k, g in enumerate(groups):
                    name = m if k == 0 else f"{m}__group{k}"
                    sd = ldir / name
                    sd.mkdir(exist_ok=True)
                    sf = sd / "other_leaf_stubs.sv"
                    sf.write_text("".join(other[x] for x in sorted(set(leafm) - set(g) - set(shared))))
                    gl, _ = idx.closure(sorted(set(g) | set(shared)))
                    gl, orig = dedup_by_pick(gl, sd, dict(idx.picks))
                    byfile[name] = [f] + cells + [str(rs), str(sf)] + gl
                    tops[name] = m
                    stubbed.add(name)
                    incs_of[name] = orig
    runs.update(byfile)

    def one(item):
        name, files = item
        d = ldir / name
        d.mkdir(exist_ok=True)
        # the top run reads leaf stubs, which keep the leaves' `include lines: their source directories are include dirs
        return name, lint(d, top if name == "top" else tops.get(name, name), files, defines, waive,
                          (list(lib) + incs_of.get(name, [])) if name == "top" or name in stubbed else ())
    res = dict(ThreadPoolExecutor(int(ab0.get("lint_jobs", 4))).map(one, sorted(runs.items())))
    errs = sum(r.get("errors", 0) for r in res.values() if r.get("ran"))
    first = [f"[{n}] {e}" for n, r in sorted(res.items()) for e in r.get("first_errors", [])][:20]
    return dict(ran=all(r.get("ran") for r in res.values()), split=True, runs=len(res), errors=errs,
                warnings=sum(r.get("warnings", 0) for r in res.values()), first_errors=first,
                failed_runs=sorted(n for n, r in res.items() if r.get("errors")),
                waived=[w for r in res.values() for w in r.get("waived", [])][:50], waivers=list(waive))


def landing_transport_rules():
    """Identity transport only; the independent landing verifier checks clock/reset/config."""
    return [
        dict(module='ot_dp_clk_landing',map={'q':'d'},
             drop_in=['clk','fclk','rst_n'],drop_out=['ready','fault'],stages=3),
        dict(module='ot_dp_clk_landing_ca',map={'q':'d'},
             drop_in=['clk','fclk','rst_n','t_rst_n'],drop_out=['ready','fault'],stages=0,stages_param='K'),
        dict(module='ot_dp_clk_landing_cas',map={'q':'d'},
             drop_in=['clk','fclk','rst_n','t_rst_n','strap_k'],drop_out=['ready','fault'],stages=0,stages_port='strap_k')]


def set_count_aligned_transport(graph,stages):
    """Use verified per-instance fixed CA latency, never unsigned modular strap K."""
    for ci,c in enumerate(graph.F.cells):
        if c.path not in stages:continue
        if c.module not in ('ot_dp_clk_landing_ca','ot_dp_clk_landing_cas'):
            raise ValueError('count-aligned latency names a non-CA cell '+c.path)
        spec=dict(graph.spec[ci],stages=int(stages[c.path]))
        spec.pop('stages_param',None);spec.pop('stages_port',None)
        graph.spec[ci]=spec


class KitSourceCredit:
    """VERIFY-PRICING-1 11-12: kit source stations a kit_source_station_pricing bind priced but did not emit.

    With asbuilt kit_source_station_pricing on, the bind takes a lane's source-kit stations out of the receiver pad
    (native_istations.annotate_kit: internal_kit_source_cycles) because the SOURCE kit inserts them (kit_istations
    u_ist_<o>_<j> before u_bout_<o>); bind_sinks.json still carries the full lane depth.  The bound RTL is therefore
    short by exactly that count on every sink whose path passes the lane's source face u_bout_<o>.  cuts:
    {(source partition, bus_out): (n, lane)} from lane_asbuilt_latency.source_cuts (LATCHECK-1's station source), so
    verify credits the same stations the as-built lane check counts.  credit(net) = the summed cuts of every cut
    u_bout_<o> on the transport chain that drives net (forwarded buses cross more than one); 0 when cuts is empty
    (switch off: the receiver pad holds them, nothing is credited)."""

    def __init__(self, G, cuts, dest_cuts=None):
        self.G = G
        want = {f"{sv_id(p)}.u_bout_{sv_id(b)}": (n, lane) for (p, b), (n, lane) in cuts.items()}
        # QC-SU-LPAD-1: receiver core pin-face chains the bind left to the receiver kit (bind_latency dest_core_cut),
        # credited on the receiver face u_bin_<i> of the sink's transport chain
        want.update({f"{sv_id(p)}.u_bin_{sv_id(b)}": (n, lane) for (p, b), (n, lane) in (dest_cuts or {}).items()})
        self.cells = {}                     # ci -> cut
        self.lane_of = {}                   # ci -> lane
        found = set()
        for ci, c in enumerate(G.F.cells):
            if G.kind[ci] != "transport":
                continue
            # want keys are sv_id names (one "_"); the emitted instance keeps a bus's "__" (u_bout_d2d_rom__x)
            k = ".".join(sv_id(x) for x in c.path.split(".")[-2:])
            if k in want:
                self.cells[ci], self.lane_of[ci] = want[k]
                found.add(k)
        self.unmatched = sorted(set(want) - found)   # a priced source face the bound netlist does not have
        self.measured, self.declared, self._memo, self._pred = {}, {}, {}, {}

    def rests_on_prediction(self, net):
        """True when the credit on net includes a face whose stations no kit netlist measured"""
        return self._pred.get(net, False)

    def credit(self, net):
        """-> (stations, [lanes]) credited on the transport chain driving net"""
        if not self.cells:
            return 0, ()
        walk = []
        G = self.G
        base = (0, ())
        for _ in range(100000):
            if isinstance(net, str):
                break
            if net in self._memo:
                base = self._memo[net]
                break
            ds = G.drv.get(net, [])
            if len(ds) != 1 or net in G.F.const_drivers:
                break
            ci, pn, bit = ds[0]
            if G.kind[ci] != "transport":
                break
            sp = G.spec[ci]
            ip = _tmap(sp, pn)
            if ip is None:
                break
            ib = G.F.cells[ci].ports[ip]
            if sp.get("replicate") and ib:
                bit = bit % len(ib)
            walk.append((net, ci, bit))
            net = ib[bit] if bit < len(ib) else "z"
        n, lanes = base
        pred = self._pred.get(net, False) if not isinstance(net, str) else False
        for nt, ci, b in reversed(walk):
            if ci in self.cells:
                m = self.measured.get(ci, {}).get(b)
                n, lanes = n + (self.cells[ci] if m is None else m), tuple(lanes) + (self.lane_of[ci],)
                pred = pred or m is None or b in self.declared.get(ci, ())
            self._memo[nt] = (n, lanes)
            self._pred[nt] = pred
        return n, lanes

    def adjust(self, s, got, net):
        """a non-glue pin source's described stage count + the credited stations -> (got, credit, raw got, lanes)"""
        if not self.cells or s[0] != "pin" or got[3]:
            return got, 0, None, ()
        kc, lanes = self.credit(net)
        if not kc:
            return got, 0, None, ()
        return got[:2] + [got[2] + kc] + got[3:], kc, got, lanes


RESET_RELAYS = ("ot_dp_rrelay", "ot_dp_rrelay_nl", "ot_dp_rgate", "ot_dp_lk")


def _reset_relays_only(F, G, net, lockq, stages):
    """walking back from net, only reset relay cells are passed before lockq's q"""
    for _ in range(stages + 16):
        ds = G.drv.get(net, [])
        if len(ds) != 1:
            return False
        ci, port, bit = ds[0]
        if ci == lockq:
            return True
        c = F.cells[ci]
        if G.kind[ci] != "transport" or c.module not in RESET_RELAYS:
            return False
        ip = _tmap(G.spec[ci], port)
        ib = c.ports.get(ip, []) if ip else []
        if bit >= len(ib):
            return False
        net = ib[bit]
    return False


def root_lock_reset(F, G, s, lock_of, die_port, net=None):
    """QC-VERIFY-LOCKQ: True when graph source s is bit 0 of the die reset root qualifier u_rst_lockq.q -- at the sink
    directly, or through reset relay cells only (RESET-RELAY-1: the die reset tree hangs off the qualifier) --
    proven structurally: d is this partition's u_rst_root synchroniser of the die reset port, both flops run on one die
    clock port, and locked is the tie (reset.source.hold) or bit 0 of exactly the declared lock leaf pin of this
    partition, direct.  lock_of(partition) -> the reset tree's 'lock' dict or None."""
    if s[0] != "pin" or tuple(s[2:4]) != ("q", 0):
        return False
    if s[4] and (net is None or not _reset_relays_only(F, G, net, s[1], s[4])):
        return False
    c = F.cells[s[1]]
    if c.module != "ot_dp_lockq" or not c.path.endswith(".u_rst_lockq"):
        return False
    prefix = c.path[:-len("u_rst_lockq")]
    lock = lock_of(prefix.split(".")[0])
    d, locked, ck = c.ports.get("d", []), c.ports.get("locked", []), c.ports.get("clk", [])
    if not lock or len(d) != 1 or len(locked) != 1 or len(ck) != 1:
        return False
    ds = G.drv.get(d[0], [])
    if len(ds) != 1:
        return False
    root, port, bit = F.cells[ds[0][0]], ds[0][1], ds[0][2]
    if root.path != prefix + "u_rst_root" or not re.fullmatch(r"ot_dp_rsync_s[23]", root.module) \
            or (port, bit) != ("sync_rst_n", 0):
        return False
    a, rck = root.ports.get("async_rst_n", []), root.ports.get("clk", [])
    if len(a) != 1 or len(rck) != 1 or tuple(G.source(a[0])[:3]) != ("top", die_port, 0):
        return False
    k = tuple(G.source(ck[0])[:3])
    if k != tuple(G.source(rck[0])[:3]) or k[0] != "top" or not str(k[1]).startswith("clk_"):
        return False
    ls = G.source(locked[0])
    if lock.get("tied"):
        return tuple(ls[:2]) == ("const", "1")
    inst, pin = lock.get("inst"), lock.get("pin")
    if not inst or not pin or ls[0] != "pin" or tuple(ls[2:5]) != (pin, 0, 0):
        return False
    return F.cells[ls[1]].path in (prefix + inst, prefix + "u_" + inst)


def base_module(name):
    """yosys module name without its parameter mangling: $paramod$<hash>\\foo or $paramod\\foo\\P=.. -> foo"""
    return re.sub(r"^\$paramod(\$[0-9a-f]+)?\\", "", name).split("\\")[0]


def comb_assigns(files):
    """{module: {output port: input port}} of the outputs a module drives by one unconditional whole-vector
    `assign out = in;`.  Strict: the output name appears in the module twice (port declaration and that assign), the
    assign stands outside any begin/end block and after a finished statement (not after if / else / case / for), and the
    module has no module-level if / case / for, `ifdef or generate.  Two definitions of a module give nothing."""
    out, seen = {}, set()
    for f in files:
        if not Path(f).is_file():                 # no source = no pass-through shown
            continue
        text = re.sub(r"//[^\n]*|/\*.*?\*/", " ", Path(f).read_text(errors="replace"), flags=re.S)
        for m in re.finditer(r"\bmodule\s+(\w+)\b(.*?)\bendmodule\b", text, re.S):
            name, body = m[1], m[2]
            if name in seen:                      # two definitions: which one was built is not known
                out.pop(name, None)
                continue
            seen.add(name)
            if re.search(r"`ifn?def\b|\bgenerate\b", body):
                continue
            # module-level if / case / for = outside every always / function block; those are taken out first
            flat, depth, kept = re.split(r"(\bbegin\b|\bend\b)", body), 0, []
            for piece in flat:
                depth += {"begin": 1, "end": -1}.get(piece, 0)
                if depth == 0:
                    kept.append(piece)
            paren = r"\((?:[^()]|\([^()]*\))*\)"     # one level of nesting
            top = re.sub(rf"\balways\w*\s*(@\s*(\*|{paren}))?\s*(if\s*{paren}(\s*end\b)?(\s*else\b(\s*end\b)?)?)?",
                         " ", " ".join(kept))
            if re.search(r"\b(if|case[zx]?|for)\s*\(", top):
                continue
            inputs = set(re.findall(r"\binput\s+(?:wire\s+|reg\s+|logic\s+)?(?:\[[^\]]*\]\s*)?(\w+)", body))
            outputs = set(re.findall(r"\boutput\s+(?:wire\s+|logic\s+)?(?:\[[^\]]*\]\s*)?(\w+)", body))
            got = {}
            for a in re.finditer(r"\bassign\s+(\w+)\s*=\s*(\w+)\s*;", body):
                o, i, before = a[1], a[2], body[:a.start()].rstrip()
                if o in outputs and i in inputs and len(re.findall(rf"\b{o}\b", body)) == 2 \
                        and re.search(r"(;|\bend|\bendcase|\bendfunction)$", before) \
                        and len(re.findall(r"\bbegin\b", before)) == len(re.findall(r"\bend\b", before)):
                    got[o] = i
            if got:
                out[name] = got
    return out


def comb_feed(F, G, assigns, ci, pin, bit, part):
    """die side of a combinational leaf output: the FIRST u_bin_* output bit of partition `part` met on the way back
    from the input that `assign pin = input;` names, same bit -> {("part.u_bin_x", bit)}; empty / None otherwise"""
    src = assigns.get(base_module(F.cells[ci].module), {}).get(pin)
    nets = F.cells[ci].ports.get(src) if src else None
    if not nets or bit >= len(nets):
        return None
    net = nets[bit]
    for _ in range(100000):
        ds = G.drv.get(net, [])
        if len(ds) != 1:
            break
        j, port, b = ds[0]
        if G.kind[j] != "transport":
            break
        names = [sv_id(x) for x in F.cells[j].path.split(".")[-2:]]
        if len(names) == 2 and names[0] == sv_id(part) and names[1].startswith("u_bin_"):
            return {(".".join(names), b)}             # the block input next to the leaf; nothing behind it counts
        ip = _tmap(G.spec[j], port)
        ib = F.cells[j].ports.get(ip, []) if ip else []
        if G.spec[j].get("replicate") and ib:
            b %= len(ib)
        if b >= len(ib):
            break
        net = ib[b]
    return set()


def through_comb_core(F, G, assigns, part, s, stop):
    """True when the kit walk left a flattened combinational leaf output through exactly the block input bit that feeds
    that leaf's assigned input on the die, directly or through a strap pad whose every data branch comes from that bit
    (kit_station_measure.strap_data_bit).  The wiring is shown, the stations are not countable."""
    end = stop[1] if stop[0] == "port" else stop[2] if stop[0] == "gate" and len(stop) == 3 else None
    if end is None or s[0] != "pin":
        return False
    m = re.fullmatch(r"(.*?)(?:\[(\d+)\])?", end)
    feed = comb_feed(F, G, assigns, s[1], s[2], s[3], part)
    return bool(feed) and (".".join((sv_id(part), sv_id("u_bin_" + m[1]))), int(m[2] or 0)) in feed


def final_verdict(ok, kstat):
    """-> (verdict, exit code).  COORD 27 Dec: a pass that rests on kit stations predicted from the plan (no measured
    netlist evidence) is not PASS: PASS_PREDICTED_CREDIT, non-zero exit."""
    if not ok:
        return "FAIL", 1
    if kstat.get("sinks_resting_on_predicted", 0):
        return "PASS_PREDICTED_CREDIT", 3
    if kstat.get("unverified_comb_core_bits", 0):
        return "PASS_UNVERIFIED_COMB_CORE", 3
    return "PASS", 0


def kit_netlists(raw, base):
    """asbuilt kit_station_netlists: manifest {"types": {type: {"netlist", "sha256", "lefs": [..]}}} -> the types dict"""
    name = raw["asbuilt"].get("kit_station_netlists")
    return json.loads((Path(base) / name).read_text())["types"] if name else {}


def measure_kit(entry, base, module):
    import kit_station_measure as KM
    data = (Path(base) / entry["netlist"]).read_bytes()
    if hashlib.sha256(data).hexdigest() != entry["sha256"]:
        raise ValueError(f"kit_station_netlists: {entry['netlist']} is not the file of the recorded sha256")
    n = KM.Netlist(data.decode(errors="replace"), KM.lef_pins([Path(base) / f for f in entry.get("lefs", [])]), module)
    return dict(out=KM.measure(n), in_=KM.measure_inputs(n))


def _leaf_key(x):
    """u_u_t_1_2 (bound die) and u_t12 (a kit's tile instance) -> t12; used only where one leaf of the partition has it"""
    return re.sub(r"^(u_)+", "", x).replace("_", "")


def kit_relates(stop, rel, leaves, pin):
    """how a kit walk stop relates to the bound leaf input / output at rel (path inside the partition), pin=(port, bit):
    'exact' = a macro stop on that very instance, pin and bit (an instance name differing only in u_ / _ is taken when
    exactly one leaf matches it) -- the only case that counts as measured; 'instance' = it stops inside that named leaf
    (flip-flop, gate, deeper macro): the instance is shown, the bit is not; 'no' = anything else."""
    if stop[0] not in ("macro", "flop", "gate"):
        return "no"
    name = re.sub(r"^u_bound\.", "", stop[1]).split("/")[0]
    head = rel.split(".")[0]
    fit = [x for x in leaves if name == x or name.startswith(x + ".")]     # u_u_red_b is not inside u_u_red
    same = name == rel or (not fit and [x for x in leaves if _leaf_key(x) == _leaf_key(name)] == [rel])
    if stop[0] == "macro" and same:
        return "exact" if (stop[2], stop[3]) == tuple(pin) else "no"
    if name == rel or name.startswith(rel + ".") or (fit and max(fit, key=len) == head):
        return "instance"
    return "no"


def kit_cannot_relate(path, stop):
    """True when one side has no name the other can be matched with: the bound leaf is an anonymous Yosys cell, or the
    kit walk ends on an anonymous gate of its flattened logic or in a clock landing (its storage stages cannot be
    counted, and a flattened leaf may pass a landed bit straight out).  Such a bit stays PREDICTED (never a plain PASS)."""
    if stop[0] in ("macro", "flop", "gate") and re.sub(r"^u_bound\.", "", stop[1]).startswith("u_cland_"):
        return True
    return "$" in path or (stop[0] == "gate" and bool(re.fullmatch(r"_\d+_", stop[1])))


def _unrelated(rec, key, n_kit, n_bound, planned, example):
    """count a bit left predicted; a kit count below the planned one is reported (it is a known count up to the stop)"""
    rec["bits_unrelated"] += 1
    if planned is not None and n_kit - n_bound < planned:
        rec["bits_unrelated_below_plan"] += 1
        if len(rec["unrelated_examples"]) < 20 and not any(e[:2] == key for e in rec["unrelated_examples"]):
            rec["unrelated_examples"].append(key + [n_kit - n_bound, planned, example])


def measured_face_credit(F, G, faces, measures, leaves, core_out=None, planned=None, assigns=None):
    """QC-KIT-MEASURE.  faces: {u_bout cell index: (partition, bus)}; measures: {partition: measure() of its type's kit};
    leaves: {partition: leaf instance names}; planned: {cell index: stations the plan predicts}.  Credit of one port bit =
    register stages the kit netlist holds behind that bit - stages the bound die holds behind it, only where kit_relates
    says 'exact'.  A bit absent from a face's row is not measured (the planned count is used, verdict PREDICTED); 0 =
    measured and not found.  core_out: {(partition, bus): declared cycles inside a hard core / soft block} -- added where
    measured; a declaration is no measurement, such bits are listed in rec["declared"].  A kit port may be wider than
    the face (its own extra top bits); the face's bits are its low bits.  -> ({ci: {bit: n}}, record)"""
    out = {}
    rec = dict(faces=0, bits=0, bits_not_matched=0, bits_unrelated=0, bits_unrelated_below_plan=0,
               bits_extra_in_kit=0, declared={}, examples=[], unrelated_examples=[],
               bits_unverified_comb_core=0, bits_unverified_below_plan=0, unverified_faces={}, unverified_examples=[])
    for ci, (part, bus) in faces.items():
        if part not in measures:
            continue
        kit = measures[part].get(bus, [])
        q = F.cells[ci].ports.get("q", [])
        rec["faces"] += 1
        row = out[ci] = {}
        rec["bits_extra_in_kit"] += max(0, len(kit) - len(q))
        for k, net in enumerate(q):
            rec["bits"] += 1
            s = G.source(net)
            path, pin = (F.cells[s[1]].path, (s[2], s[3])) if s[0] == "pin" else ("", None)
            how = "no"
            if k < len(kit) and len(kit) >= len(q) and path:
                if kit_cannot_relate(path, kit[k][1]):
                    how = "instance"
                elif path.startswith(part + "."):
                    how = kit_relates(kit[k][1], path[len(part) + 1:], leaves.get(part, ()), pin)
            if how == "no" and assigns and k < len(kit) and len(kit) >= len(q) and path.startswith(part + ".") \
                    and through_comb_core(F, G, assigns, part, s, kit[k][1]):
                rec["bits_unverified_comb_core"] += 1        # not measured: absent from the row, so predicted
                face = f"{part}.{bus} <- {path[len(part) + 1:]}.{pin[0]}"
                rec["unverified_faces"][face] = rec["unverified_faces"].get(face, 0) + 1
                # the kit count spans both sides of the core, so a count below plan proves missing stations
                n_plan = (planned or {}).get(ci)
                if n_plan is not None and kit[k][0] - s[4] < n_plan:
                    rec["bits_unverified_below_plan"] += 1
                    if not any(e[0] == face for e in rec["unverified_examples"]) and len(rec["unverified_examples"]) < 20:
                        rec["unverified_examples"].append([face, kit[k][0] - s[4], n_plan, kit[k][1]])
                continue
            if how == "instance":
                _unrelated(rec, [part, bus], kit[k][0], s[4], (planned or {}).get(ci), kit[k][1])
                continue
            ok = how == "exact" and kit[k][0] >= s[4]
            row[k] = kit[k][0] - s[4] if ok else 0
            extra = (core_out or {}).get((part, bus), 0)
            if ok and extra:
                row[k] += extra
                rec["declared"].setdefault(ci, set()).add(k)
            if not ok:
                rec["bits_not_matched"] += 1
                if len(rec["examples"]) < 20:
                    rec["examples"].append([part, bus, k, kit[k] if k < len(kit) else None, path, s[4] if path else None])
    return out, rec


def bound_ends(F, G, net, limit=4096):
    """forward in the bound die from net -> {(leaf input net, cell path, (pin, bit))} of every leaf input it reaches through
    transports; None when anything else reads it"""
    ends, todo, seen = set(), [net], set()
    while todo:
        x = todo.pop()
        if x in seen:
            continue
        seen.add(x)
        if len(seen) > limit:
            return None
        for ci, port, bit in G.loads.get(x, ()):
            if G.kind[ci] == "leaf":
                ends.add((x, F.cells[ci].path, (port, bit)))
            elif G.kind[ci] == "transport":
                sp, c = G.spec[ci], F.cells[ci]
                if port in sp.get("drop_in", ()):
                    return None
                hit = False
                for op in c.ports:
                    ip = _tmap(sp, op)
                    if ip != port:
                        continue
                    for j, o in enumerate(c.ports[op]):
                        if (j % len(c.ports[ip]) if sp.get("replicate") else j) == bit:
                            hit = True
                            todo.append(o)
                if not hit:
                    return None
            else:
                return None
    return ends


def measured_dest_credit(F, G, faces, measures, leaves, planned=None):
    """the receiver side of measured_face_credit.  faces: {u_bin cell index: (partition, bus)}.  Credit of one bit = the
    one depth at which the kit netlist delivers the port bit - the one depth at which the bound die delivers it, only
    where every kit end is 'exact' on a bound sink and every bound sink is reached.  -> ({ci: {bit: n}}, record)"""
    out = {}
    rec = dict(faces=0, bits=0, bits_not_matched=0, bits_unrelated=0, bits_unrelated_below_plan=0, examples=[],
               unrelated_examples=[])
    for ci, (part, bus) in faces.items():
        if part not in measures:
            continue
        kit = measures[part].get(bus, [])
        d = F.cells[ci].ports.get("d", [])
        rec["faces"] += 1
        row = out[ci] = {}
        for k, net in enumerate(d):
            rec["bits"] += 1
            up, ends = G.source(net), bound_ends(F, G, net)
            got = kit[k] if k < len(kit) and len(kit) >= len(d) else None
            bound = set()
            if ends and up[0] == "pin":
                for x, _, _ in ends:
                    s = G.source(x)
                    bound.add(s[4] - up[4] if s[:4] == up[:4] else None)
            one = len(bound) == 1 and None not in bound and all(p.startswith(part + ".") for _, p, _ in ends)
            sinks = {(p[len(part) + 1:], pin) for _, p, pin in ends or ()}
            hit, loose, wrong = set(), 0, 0
            for _, s in got or ():
                exact = {(r, pin) for r, pin in sinks if kit_relates(s, r, leaves.get(part, ()), pin) == "exact"}
                if exact:
                    hit |= exact
                elif len(s) > 1 and (any(kit_cannot_relate(r, s) for r, _ in sinks or {("", None)})
                                     or any(kit_relates(s, r, leaves.get(part, ()), pin) == "instance" for r, pin in sinks)):
                    loose += 1
                else:
                    wrong += 1
            if got and loose and not wrong:
                _unrelated(rec, [part, bus], min(n for n, _ in got), min((n for n in bound if n is not None), default=0),
                           (planned or {}).get(ci), got[0][1])
                continue
            ok = one and bool(got) and not wrong and hit == sinks and len({n for n, _ in got}) == 1 \
                and got[0][0] >= next(iter(bound))
            row[k] = got[0][0] - next(iter(bound)) if ok else 0
            if not ok:
                rec["bits_not_matched"] += 1
                if len(rec["examples"]) < 20:
                    rec["examples"].append([part, bus, k, got[:4] if got else got, sorted(bound, key=repr),
                                            sorted(p for _, p, _ in ends or ())[:4]])
    return out, rec


def kit_source_cuts(out, raw, predicted=None):
    """{(source partition, bus_out): (n, lane)} of a bind dir made with raw['asbuilt'] kit_source_station_pricing"""
    sel = raw["asbuilt"].get("kit_source_station_pricing")
    if not sel:
        return {}
    import lane_asbuilt_latency as LAL
    rows, module_of, ptype_of, types, _land, _pm = LAL.load_bind_dir(out, raw)
    cuts = LAL.source_cuts(raw, rows, module_of, ptype_of, types, sel)
    core = LAL.source_core_cuts(raw, rows, module_of, ptype_of, types, sel)
    if predicted is not None:
        predicted.update(source_bus_chain_stations=sum(n for n, _ in cuts.values()),
                         source_core_chain_stations=sum(n for n, _ in core.values()))
    for k, (n, lane) in core.items():
        cuts[k] = (cuts.get(k, (0, lane))[0] + n, lane)
    return cuts


def kit_dest_cuts(out):
    """QC-SU-LPAD-1: {(receiver partition, bus_in): (n, lane)} of the bind_latency rows with dest_core_cut"""
    f = Path(out) / "bind_latency.json"
    if not f.is_file():
        return {}
    return {(r["dst"], r["bus_in"]): (int(r["dest_core_cut"]), r.get("lane"))
            for r in json.loads(f.read_text()).get("buses", []) if r.get("dest_core_cut")}


def native_lib_stubs(lib, vdir):
    """Interface-only leaf stubs for the NATIVE Yosys verify read.

    Verify always parses with read_verilog -sv, even when elaboration used slang
    (which accepts typed string parameters, e.g. the ROM macro VIAMAP/INSTANCE).
    Native Yosys rejects `parameter string`, so the stub file -- a black-box
    interface only, never a verification body -- is staged with untyped
    string-valued parameters (same literal defaults). Real sources unchanged."""
    if not lib:
        return []
    stub = E.lib_stubs(lib, vdir / "lib_stubs.sv")
    staged, _rec = E.string_parameter_compat([stub], vdir / "string_parameter_compat")
    return staged


PORT_RE = re.compile(r"\b(input|output|inout)\s+(?:wire\s+|logic\s+|reg\s+)?(?:signed\s+)?"
                     r"(?:\[\s*(\d+)\s*:\s*(\d+)\s*\]\s*)?([A-Za-z_]\w*)(?=\s*(?:,|\)|$))")


def stub_ifaces(text):
    """{module: {port: (dir, width)}} of the ANSI-header stubs in text with numeric ranges (the lib_stubs form)."""
    out = {}
    for m in re.finditer(r"^\s*module\s+([A-Za-z_]\w*)\b(.*?)\)\s*;", text, re.S | re.M):
        hdr = re.sub(r"^\s*#\s*\(.*?\)\s*\(", "(", m.group(2), flags=re.S)
        ports = {p.group(4): (p.group(1), abs(int(p.group(2)) - int(p.group(3))) + 1 if p.group(2) else 1)
                 for p in PORT_RE.finditer(hdr)}
        # a port this form cannot read (parametric range, packed type): no interface rather than a wrong one
        out[m.group(1)] = ports if len(ports) == len(re.findall(r"\b(?:input|output|inout)\b", hdr)) else None
    return out


def core_split_stubs(raw_ab, rep, stub_text, vdir):
    """Interface stubs for the leaves asbuilt.core_splits creates (e.g. qkd_kvs_pc -> qkd_kvs_pcc + qkd_kvs_pcf).

    The split leaves are hard leaves with no RTL source, so the lib stubs never define them and bound.ys stops on
    an undefined module.  Interfaces: bind_report core_split_ifaces (the final bind cells, exact), else derived from
    the source leaf's stub by the same port transform.  A split leaf that a lib file already defines keeps that."""
    specs = raw_ab.get("core_splits") or []
    if not specs:
        return []
    import bind_core_split
    have = stub_ifaces(stub_text)
    ifs = rep.get("core_split_ifaces") or bind_core_split.derived_ifaces(specs, have.get)
    body = []
    for mod, e in sorted(ifs.items()):
        if mod in have:
            continue
        ps = ", ".join(f"parameter {p} = 0" for p in e.get("params", []))
        pl = ",\n".join(f"    {d} wire [{w - 1}:0] {p}" for p, (d, w) in e["ports"].items())
        body.append(f"// core_splits leaf (no source): interface as bound\nmodule {mod}{f' #({ps})' if ps else ''} (\n"
                    f"{pl}\n);\nendmodule\n")
    if not body:
        return []
    f = vdir / "core_split_stubs.sv"
    f.write_text("\n".join(body))
    return [str(f)]


TECH_CELL_STUBS = {"HB4xp67_ASAP7_75t_R": "module HB4xp67_ASAP7_75t_R(input A, output Y);\nendmodule\n"}


def tech_cell_stubs(files, vdir):
    """Interface stubs for the technology cells the bind cells instantiate under `ifdef SYNTHESIS (Yosys defines it): the HB4 of
    ot_dp_hd has no source in the bind, and hierarchy -check stopped on it (C-VERIFY-HB4-STUB, S81 formF replay f3)."""
    used = sorted(n for n in TECH_CELL_STUBS if any(re.search(rf"\b{n}\s+\w", Path(f).read_text(errors="replace"))
                                                    for f in files if Path(f).name == "bind_cells.sv"))
    if not used:
        return []
    f = vdir / "tech_cell_stubs.sv"
    f.write_text("".join(TECH_CELL_STUBS[n] for n in used))
    return [str(f)]


def other_bind_files(out, rep, srcs):
    """VERIFY-OWN-FILES 12-26: bind_report.json and bind.f hold absolute paths, so verify in a COPIED bind folder re-elaborated the original's RTL
    and passed whatever stood in the copy.  -> findings: a generated file (bind_report files[]) outside OUT, or a bind.f / library line that another
    bind folder wrote.  Source tree files lie outside OUT in every bind and are no finding."""
    out = Path(out).resolve()
    inside = lambda f: Path(f).resolve().is_relative_to(out)
    wrote = {}                                           # folder -> what the bind in it wrote (None: no bind there)

    def owner(f):
        f = Path(f).resolve()
        for d in f.parents:
            if d not in wrote:
                r = d / "bind_report.json"
                try:
                    q = json.loads(r.read_text()) if r.is_file() else {}
                    wrote[d] = {str(Path(x).resolve()) for k in ("files", "extra_lib") for x in q.get(k) or []}
                except (OSError, ValueError, AttributeError):
                    wrote[d] = {str(f)}                  # an unreadable report: take the file as that bind's own
            if str(f) in wrote[d]:
                return d
        return None

    gen = [str(f) for f in rep["files"]]
    bad = [f"bind_report.json files: {f}" for f in gen if not inside(f)]
    fl = out / "bind.f"
    named = [("bind.f", x) for x in fl.read_text().split("\n") if x.strip()] if fl.is_file() else []
    named += [("asbuilt_sources.json", x) for k in ("lib", "full", "tops") for x in srcs.get(k) or []]
    named += [("bind_report.json extra_lib", x) for x in rep.get("extra_lib") or []]
    for src, f in dict.fromkeys((n, str(x)) for n, x in named):
        if not inside(f) and (f in gen or owner(f)):
            bad.append(f"{src}: {f}")
    return bad


def pair_cell_sources(raw, base, have_files):
    """PAIR-CELL-SRC: the pair_cdc cells the bind adds (ot_pair_*, ot_qc_start_out) are not in the elab closure: their sources come
    from the as-built files, else rtl/qwen_split/<cell>.sv; a cell a listed source already names is not added twice."""
    import pair_cdc
    base, have, out = Path(base), {Path(f).stem for f in have_files}, []
    for f in list(raw["asbuilt"].get("files", [])) + [f"rtl/qwen_split/{n}.sv" for n in pair_cdc.EMITTED]:
        stem = Path(f).stem
        if (stem.startswith("ot_pair_") or stem == "ot_qc_start_out") and stem not in have and (base / f).is_file():
            have.add(stem)
            out.append(str((base / f).resolve()))
    return out


def verify_defines(raw):
    """VERIFY-TYPE-DEFINES: the as-built defines plus every type's verilog_defines (ports under `ifdef, e.g. OT_TXDP_SEL, exist in the
    bound RTL).  One yosys run has one define set, so two values of one macro across types stop the verify."""
    ds = list(raw["asbuilt"].get("defines", []))
    ds += sorted({x for t in raw.get("partition_types", {}).values() for x in (t.get("verilog_defines") or [])} - set(ds))
    by = {}
    for d in ds:
        by.setdefault(str(d).split("=")[0], set()).add(str(d))
    bad = {k: sorted(v) for k, v in by.items() if len(v) > 1}
    if bad:
        raise ValueError(f"verify: one macro with two values across types: {bad}")
    return ds


def cmd_verify(a):
    import bind as _b
    _b._AB_OVERRIDE["path"] = getattr(a, "asbuilt", None)
    raw = load_plan(a.plan)
    out = Path(a.out).resolve()
    old = out / "verify_report.json"
    if old.is_file():                 # a verify that refuses must not leave an earlier PASS standing
        old.replace(out / "verify_report.prev.json")
    from bind_sink_sidecar import required_sink_sidecar
    try:
        sink_path = required_sink_sidecar(out)
    except (FileNotFoundError, ValueError) as exc:
        print(f"bind: ERROR {exc}")
        return 2
    rep = json.loads((out / "bind_report.json").read_text())
    if "kit_station_evidence" in raw["asbuilt"]:
        print("bind: verify REFUSED: asbuilt.kit_station_evidence is not supported (a text search of a kit is not "
              "evidence; no measured netlist form exists yet); nothing was verified.")
        return 2
    require_declared(raw["asbuilt"], _b.plan_base(a.plan, raw))    # before the multi-hour read, not after it
    srcs = json.loads((out / "asbuilt_sources.json").read_text())
    gen = [f for f in rep["files"]]
    foreign = other_bind_files(out, rep, srcs)
    if foreign:
        print(f"bind: verify REFUSED: {len(foreign)} file(s) of another bind folder would be read instead of {out}; nothing was verified. "
              f"First: {'; '.join(foreign[:3])}. A copied bind can't be verified: bind into this folder, or verify the original.")
        return 2
    top = f"{sv_id(raw['die']['name'])}_bound_top"
    dissolve = sorted({t["module"] for t in rep["types"].values()})     # as bound (variants / renamed included)
    dissolve = sorted(set(dissolve) | {g["module"] for gs in rep.get("bound_groups", {}).values() for g in gs})
    ab = dict(netlist=[f for f in gen if f.endswith("_bound_top.sv")], top=top, dissolve=dissolve,
              defines=verify_defines(raw), substitute={})
    full = [f for f in gen if not f.endswith("_bound_top.sv")]
    rs = Path(E.REPO / "rtl/lib/ot_reset_sync.sv")
    # leaf interfaces: lib files, files of dissolved parents that also define leaves (not the die top / shims), variants
    pfull = [f for f in srcs.get("full", []) if f not in srcs.get("tops", []) and not Path(f).name.startswith("shim_")]
    lib = [f for f in srcs.get("lib", []) + pfull + rep.get("extra_lib", []) if f not in full] + \
        ([str(rs)] if str(rs) not in srcs.get("lib", []) else [])
    lib += pair_cell_sources(raw, _b.plan_base(a.plan, raw), lib + full)
    vdir = out / "verify"
    vdir.mkdir(exist_ok=True)
    sc = vdir / "bound.ys"
    js = vdir / "bound.json"
    ylib = native_lib_stubs(lib, vdir)
    ylib += core_split_stubs(raw["asbuilt"], rep, (vdir / "lib_stubs.sv").read_text() if lib else "", vdir)
    ylib += tech_cell_stubs(full, vdir)
    sc.write_text(E.yosys_script(ab, ab["netlist"], full, ylib, js, check=True, inc_files=lib))
    mounts = [out, E.REPO] + [Path(f).parent for f in lib]
    roots = sorted({str(Path(m).resolve()) for m in mounts}, key=len)
    mounts = [m for i, m in enumerate(roots) if not any(m.startswith(r + "/") for r in roots[:i])]
    E.run_yosys(sc, vdir / "bound.yosys.log", mounts, a.mem)
    F = E.flatten(json.loads(js.read_text()), top)
    errs = []
    vr = dict(VERIFY_RULES)
    landing_table=None;landing_verify=None
    if raw['asbuilt'].get('clock_landing_table'):
        landing_file=(Path(_b.plan_base(a.plan,raw))/raw['asbuilt']['clock_landing_table']).resolve()
        landing_table=json.loads(landing_file.read_text())
        vr['transport']=vr['transport']+landing_transport_rules()

    vr["clocks"], vr["resets"], vr["map"] = [], [], {}
    names = json.loads((out / "bind_names.json").read_text())
    R = Rules(vr)
    R.keep_source = set(names)          # as-built leaves the bind emitted are never reset/clock sources
    G = Graph(F, R, errs)
    sinks = json.loads(sink_path.read_text())
    if landing_table:
        import clock_landing_verify as CLV
        live_widths={}
        for bus in json.loads((out/'bind_latency.json').read_text())['buses']:
            if bus.get('lane'):
                lane=bus['lane'];width=bus['width']
                if lane in live_widths and live_widths[lane]!=width:
                    raise ValueError('landing verify: inconsistent live lane width '+lane)
                live_widths[lane]=width
        landing_verify=CLV.Verification(F,G,raw,landing_table,names,live_widths=live_widths,plan_path=Path(a.plan))
        set_count_aligned_transport(G,landing_verify.transport_stages)
    clk_top = {}
    for pn, (d, bits) in F.top_ports.items():
        if pn.startswith("clk_"):
            clk_top[pn] = pn[4:]

    def gdesc(s):
        k = s[0]
        if k == "pin":
            c = F.cells[s[1]]
            p = names.get(c.path, c.path) if G.kind[s[1]] != "glue" else None
            return ["pin", f"{p}.{s[2]}[{s[3]}]" if p else None, s[4], G.kind[s[1]] == "glue"]
        if k == "top":
            if s[1] in clk_top:
                return ["clk", clk_top[s[1]]]
            if raw.get("reset", {}).get("release") == "wavefront" and s[1] == "rst_n":
                return ["rst", "low"]  # native hard-partition delivered reset; timing checked by offsets
            return ["top", s[1]]
        if k == "reset":
            return ["rst", s[1]]
        if k in ("or", "and"):
            return [k, sorted(gdesc(x)[1] for x in s[1] if x[0] == "pin")]
        if k == "const":
            return ["tied", s[1]]
        return [k]

    # QC-NK-HOLD A+P: declared core-input pipeline cycles (bind.core_input_pipe): the as-built stage count of those
    # sinks + D is the expected bound count (EQ with the cycle declared); every other sink is unchanged
    _pf = out / "bind_core_input_pipe.json"
    core_pipe = json.loads(_pf.read_text()) if _pf.is_file() else {}
    cnt_pipe = 0
    n_pred = 0
    # BIN-COPY (N4.1, asbuilt.land_pad_tail_split.wire_leaves): sinks the bind re-pointed from a pure-wiring leaf output
    # to a kept copy of the in-boundary flop feeding that leaf (bind_bin_copies.json).  Accepted only when (1) the
    # as-built driver of the sink IS the recorded leaf output with 0 stages, (2) the leaf module is pure wiring and maps
    # that output bit to the recorded input bit -- proven HERE from the RTL (bind_wire_leaf), not from the record -- and
    # (3) the sink then sees exactly the source and stage count of that leaf input bit (its own bind_sinks row).
    _bf = out / "bind_bin_copies.json"
    bin_copies = json.loads(_bf.read_text()).get("sinks", {}) if _bf.is_file() else {}
    bin_want, bin_bad = {}, []
    if bin_copies:
        import bind_wire_leaf as WL
        from bind import plan_base as _pb
        _base = _pb(a.plan, raw)
        _idx = E.module_index(raw["asbuilt"].get("rtl_roots", ["rtl"]), raw["asbuilt"].get("files", []), _base)
        leaf_mod = {names[c.path]: c.module for c in F.cells if c.path in names}
        _maps = {}
        rx_pin = re.compile(r"(.+)\.(\w+)\[(\d+)\]")
        for key, r in sorted(bin_copies.items()):
            mt, ml = rx_pin.fullmatch(r.get("through", "")), rx_pin.fullmatch(r.get("leaf_in", ""))
            mod = leaf_mod.get(mt.group(1)) if mt and ml and mt.group(1) == ml.group(1) else None
            if mod is None:
                bin_bad.append((key, "record does not name one bound leaf"))
                continue
            if mod not in _maps:
                try:
                    _maps[mod] = WL.leaf_map(raw["asbuilt"], _base, mod, _idx)
                except ValueError as exc:
                    _maps[mod] = str(exc)
            wm = _maps[mod]
            if isinstance(wm, str):
                bin_bad.append((key, wm))
            elif wm.get((mt.group(2), int(mt.group(3)))) != (ml.group(2), int(ml.group(3))):
                bin_bad.append((key, f"{mod}: {mt.group(2)}[{mt.group(3)}] is not wired from {ml.group(2)}[{ml.group(3)}]"))
            elif list((sinks.get(key) or [None] * 4)[:4]) != ["pin", r["through"], 0, False]:
                bin_bad.append((key, f"as-built driver is not {r['through']} with 0 stages"))
            elif not sinks.get(r["leaf_in"]):
                bin_bad.append((key, f"{r['leaf_in']} has no as-built sink row"))
            else:
                bin_want[key] = sinks[r["leaf_in"]]
    reg_parts = {sv_id(p) for p in rep.get("registered_pins", {})}
    cnt = dict(compared=0, matched=0, mismatched=0, glue_unmatched=0, unbound=0, tied=0, undriven=0, multiply_driven=0, plan_driven=0)
    mism, tied_ex = [], []
    seen = set()
    # VERIFY-PRICING-1: kit source stations priced in the lane but inserted later by the source kit (switch on only)
    predicted = {}
    kcuts = kit_source_cuts(out, raw, predicted)
    dcuts = kit_dest_cuts(out)
    kit = KitSourceCredit(G, kcuts, dcuts)
    netlists = kit_netlists(raw, _b.plan_base(a.plan, raw))
    measured_rec = None
    if netlists:
        ptype = {sv_id(p["name"]): p["type"] for p in raw.get("partitions", [])}
        base_ = _b.plan_base(a.plan, raw)
        by_type, faces, leaves = {}, {}, {}
        src_keys = {f"{sv_id(p)}.u_bout_{sv_id(b)}": (sv_id(p), b) for p, b in kcuts}
        dst_keys, dfaces = {f"{sv_id(p)}.u_bin_{sv_id(b)}": (sv_id(p), b) for p, b in dcuts}, {}
        for ci, c in enumerate(F.cells):
            k = ".".join(sv_id(x) for x in c.path.split(".")[-2:])
            if ci in kit.cells and k in src_keys:
                faces[ci] = src_keys[k]
            elif ci in kit.cells and k in dst_keys:
                dfaces[ci] = dst_keys[k]
            if G.kind[ci] == "leaf":
                part, _, rest = c.path.partition(".")
                leaves.setdefault(part, set()).add(rest.split(".")[0])
        both = list(faces.values()) + list(dfaces.values())
        for part, _bus in both:
            t = ptype.get(part)
            if t in netlists and t not in by_type:
                by_type[t] = measure_kit(netlists[t], base_, raw["partition_types"][t].get("module", t))
        have = {p: by_type[ptype[p]] for p, _ in both if ptype.get(p) in by_type}
        import core_latency as CORE
        core_out = {(p, b): CORE.out_cycles(raw["partition_types"].get(ptype[p]), b) for p, b in faces.values() if p in ptype}
        kit.measured, measured_rec = measured_face_credit(F, G, faces, {p: m["out"] for p, m in have.items()}, leaves,
                                                          core_out, kit.cells, comb_assigns(lib))
        kit.declared = measured_rec.pop("declared")
        measured_rec["bits_resting_on_declared_core_cycles"] = sum(map(len, kit.declared.values()))
        dmeas, measured_rec["receiver"] = measured_dest_credit(F, G, dfaces, {p: m["in_"] for p, m in have.items()}, leaves,
                                                         kit.cells)
        kit.measured.update(dmeas)
        # KIT-NETLIST-BINDING: nothing ties a manifest netlist to the database that was built, so a measured count is
        # not sign-off evidence: it can fail a sink, but every bit it credits stays predicted (never a plain PASS)
        for ci, row in kit.measured.items():
            kit.declared[ci] = set(kit.declared.get(ci, ())) | set(row)
        measured_rec["netlist_bound_to_built_db"] = False
        measured_rec["netlists"] = {t: netlists[t]["sha256"] for t in by_type}
    kstat = dict(pricing=raw["asbuilt"].get("kit_source_station_pricing", False), lanes_priced=len(kcuts),
                 stations_priced=sum(n for n, _ in kcuts.values()), faces_unmatched=kit.unmatched[:50],
                 n_faces_unmatched=len(kit.unmatched), sinks=0, raw_mismatched_credited_match=0,
                 raw_matched_credited_mismatch=0, mismatched_both=0, matched_both=0, by_lane={},
                 cut_by_lane={lane: n for n, lane in kcuts.values()},
                 dest_core_lanes=len(dcuts), dest_core_stations=sum(n for n, _ in dcuts.values()))
    import leaf_reset_from as LRF
    lrf = LRF.verify_map(raw)      # opt-in leaf_reset_from: a named pin must see exactly the named reset output
    import leaf_output_via as LOV      # opt-in leaf_output_via: every reader of a named output must see exactly the detour's output
    lov = LOV.verify_maps(raw, [(c.path.split(".")[0], names.get(c.path)) for ci, c in enumerate(F.cells)
                                if G.kind[ci] == "leaf" and names.get(c.path)]) if any(
        t.get(LOV.KEY) for t in (raw.get("partition_types") or {}).values()) else None
    import leaf_input_copies as LIC    # opt-in leaf_input_copies: every bit of the added port must see the source and stages of the pin it copies
    lic = LIC.verify_map(raw, [(c.path.split(".")[0], names.get(c.path)) for ci, c in enumerate(F.cells)
                               if G.kind[ci] == "leaf" and names.get(c.path)])
    import reset_tree as RT
    die_port = RT.die_reset_port(SimpleNamespace(reset=raw.get("reset") or {}, die=raw.get("die") or {}, path=a.plan))
    types_of = {sv_id(p["name"]): p["type"] for p in raw.get("partitions", [])}
    def lock_of(part):
        return (landing_verify.reset_tree(types_of[part]) or {}).get("lock") if landing_verify and part in types_of else None
    for ci, c in enumerate(F.cells):
        if G.kind[ci] in ("transport", "reducer", "source", "glue"):
            continue
        ap = names.get(c.path)
        if ap is None:
            continue
        seen.add(ap)
        for pn, bits in c.ports.items():
            if G.dirs[ci].get(pn) != "input":
                continue
            for i, b in enumerate(bits):
                key = f"{ap}.{pn}[{i}]"
                want = bin_want.get(key) or sinks.get(key)
                if key in lic and want is None:
                    want = sinks.get(lic[key]) or ["pin", f"{lic[key]}: not in the as-built map", 0, False]
                if lrf:
                    want = LRF.wanted(lrf.get(c.path.split(".")[0]), ap, pn, want)
                if lov:
                    want = LOV.wanted(lov, key, want)
                dpipe = core_pipe.get(f"{ap}.{pn}[{i}]") or core_pipe.get(f"{ap}.{pn}")    # KV-PVGEN: per-bit records
                if want and want[0] == "pin" and dpipe:
                    want = list(want[:2]) + [want[2] + int(dpipe)] + list(want[3:])
                    cnt_pipe += 1
                original=landing_verify.observer_input(c,pn,i) if landing_verify else None
                s = G.source(original if original is not None else b)
                got = gdesc(s)
                got, kc, raw_got, klanes = kit.adjust(s, got, original if original is not None else b)
                if kc:
                    kstat["sinks"] += 1
                    for ln in klanes:
                        kstat["by_lane"][ln] = kstat["by_lane"].get(ln, 0) + 1
                if got[0] in ("undriven", "dropped"):
                    cnt["undriven"] += 1
                    cnt["unbound"] += 1
                if want and want[0] == "plan":
                    # a plan-cell driven input: a live driver; a same-partition plan cell / leaf must be the one named
                    cnt["plan_driven"] += 1
                    if got[0] in ("pin", "clk", "rst", "or", "and") and (want[1] is None or got[0] == "pin" and got[1] == want[1]):
                        cnt["compared"] += 1
                        cnt["matched"] += 1
                        continue
                # a declared literal (bind.py: proven-dead input of asbuilt.dead_input_proofs / internal primitive
                # literal) is emitted as 1'b<v> by design: it matches only its own declared value (DIE-S81-30 10-29)
                declared = declared_constant(want, got)
                if got[0] == "tied" and not declared:
                    cnt["tied"] += 1
                    if len(tied_ex) < 50:
                        tied_ex.append((key, want, got))
                if got[0] == "tied" and declared:
                    got = want          # a declared strap (partition parameter) / literal carries the as-built value
                if got[0] == "multi":
                    cnt["multiply_driven"] += 1
                if want is None:
                    mism.append((key, "not in as-built", got))
                    cnt["mismatched"] += 1
                    continue
                cnt["compared"] += 1
                if want[0] == "pin" and (want[3] or got[0] == "pin" and got[3]):
                    cnt["glue_unmatched"] += 1
                    continue
                if want == ["rst", "low"] and got == ["top", "rst_n"] and c.path.split(".")[0] in reg_parts:
                    # registered-pin hard partition (bind.py reg_hard): no synchroniser of ours inside the bare
                    # macro, its leaf reset is the delivered die reset (arst_n) as in a wavefront hard partition
                    got = want
                if want == ["rst", "low"] and got[0] == "pin" and root_lock_reset(F, G, s, lock_of, die_port,
                                                                        original if original is not None else b):
                    got = want          # the die reset, held by the proven root qualifier u_rst_lockq
                if want == ["start"] and got == ["rst", "low"]:
                    # local START tap start_t<k> = ot_dp_rgate(raw reset, run): its reset leg traces to the die reset
                    # (run is dropped like on every gated tap); START timing is proven by the lockstep tests
                    got = want
                if landing_verify and want[0]=='clk':
                    part=c.path.split('.')[0]
                    regions={sv_id(p):r for p,r in landing_verify.region.items()}
                    if part in regions and got==['clk','region_'+sv_id(regions[part])]:
                        got=want  # exact region clock proved against this actual leaf partition
                ok = want[:3] == got[:3] if want[0] == "pin" else want == got
                if kc:
                    raw_ok = want[:3] == raw_got[:3] if want[0] == "pin" else want == raw_got
                    kstat["raw_mismatched_credited_match" if ok and not raw_ok else
                          "raw_matched_credited_mismatch" if raw_ok and not ok else
                          "matched_both" if ok else "mismatched_both"] += 1
                if kc and ok and not raw_ok and kit.rests_on_prediction(original if original is not None else b):
                    n_pred += 1
                if ok:
                    cnt["matched"] += 1
                else:
                    cnt["mismatched"] += 1
                    if len(mism) < 200:
                        mism.append((key, want, got) + ((dict(kit_source_credit=kc, raw=raw_got),) if kc else ()))
    predicted["receiver_core_stations"] = sum(n for n, _ in dcuts.values())
    predicted["sinks_resting_on_predicted"] = kstat["sinks_resting_on_predicted"] = n_pred
    if measured_rec is not None:
        predicted["unrelated_bits_below_plan"] = dict(source=measured_rec["bits_unrelated_below_plan"],
                                                      receiver=measured_rec["receiver"]["bits_unrelated_below_plan"])
        # COORD 27 Dec: listed on its own, never counted as matched, and no clean PASS while one exists
        kstat["unverified_comb_core_bits"] = measured_rec["bits_unverified_comb_core"]
        kstat["unverified_comb_core_label"] = "unverified (combinational FE core)"
        predicted["unverified_bits_below_plan"] = measured_rec["bits_unverified_below_plan"]
    kstat["predicted"] = predicted
    if measured_rec is not None:
        kstat["measured"] = measured_rec
    cnt["pipe_declared"] = cnt_pipe   # sinks compared with a declared +D core-input pipe (bind_core_input_pipe.json)
    if bin_copies:
        cnt["bin_copy"] = len(bin_want)   # sinks compared as their pure-wiring leaf's input bit (bind_bin_copies.json)
        errs.extend(f"BIN_COPY {k}: {why}" for k, why in bin_bad[:50])
    kit._memo.clear()                 # per-net credit cache: free it before the multi-job lint (S81 memcg 230 GB)
    del sinks
    missing = sorted(set(names.values()) - seen)
    # lint: the bound RTL plus the full RTL closure of every leaf master (unchanged as-built sources)
    from bind import plan_base
    ab0 = raw["asbuilt"]
    base = plan_base(a.plan, raw)
    idx = E.module_index(ab0.get("rtl_roots", ["rtl"]), ab0.get("files", []), base)
    prefer = [str(Path(base) / f) if not Path(f).is_absolute() else f for f in ab0.get("prefer", [])]
    leafm = sorted({c.module for ci, c in enumerate(F.cells) if G.kind[ci] == "leaf"})
    prefer += rep.get("extra_lib", [])
    LS = LintSources(ab0, base, rep, idx, prefer)
    cl, cl_missing = LS.closure(leafm)
    gen_rtl = [f for f in rep["files"]]
    if not ab0.get("lint_split"):
        lt = lint(out, top, cl + gen_rtl + [str(rs)], verify_defines(raw), ab0.get("lint_waive", []))
    else:
        lt = lint_split(out, top, F, G, gen_rtl, LS, prefer, rs, lib, dict(ab0, defines=verify_defines(raw)))
    lt["closure_files"], lt["closure_missing"] = len(cl), cl_missing
    lt["closure_added"] = dict(sorted(LS.added.items())[:200])
    lt["closure_ambiguous"] = {k: v[:4] for k, v in sorted(LS.ambiguous.items())[:50]}
    landing_result=landing_verify.report() if landing_verify else None
    if landing_result:errs.extend('CLOCK_LANDING '+e for e in landing_result['errors'])
    v = dict(clock_landing=landing_result,top=top, cells=len(F.cells), leaves_missing=len(missing), leaves_missing_examples=missing[:20],
             counts=cnt, kit_source_credit=kstat, mismatches=mism[:200], tied_examples=tied_ex, graph_errors=errs[:50], lint=lt,
             asbuilt_proof=rep["proof"], asbuilt_errors=rep["n_errors"])
    ok = (cnt["mismatched"] == 0 and cnt["unbound"] == 0 and cnt["tied"] == 0 and cnt["multiply_driven"] == 0 and
          not missing and not errs and rep["n_errors"] == 0 and (not lt.get("ran") or lt.get("errors") == 0))
    v["verdict"], code = final_verdict(ok, kstat)
    (out / "verify_report.json").write_text(json.dumps(v, indent=1))
    print(json.dumps(dict(verdict=v["verdict"], **cnt, leaves_missing=len(missing), lint=lt.get("errors"),
                          asbuilt_errors=rep["n_errors"], kit_source_credited=kstat["sinks"],
                          kit_source_lanes=kstat["lanes_priced"],
                          predicted_credit=kstat["predicted"])))
    for m in mism[:10]:
        print("  ", m)
    return code
