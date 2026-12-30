"""Resolve the selected slice's actual source components for native lowering.

This follows existing wrapper instances. It does not change any master or
qualify a physical binding. OT_S81_SELECTED_ASBUILT_MANIFEST selects the exact
binder file/preference map. OT_S81_SELECTED_CHILD_FILES may explicitly name
implementation children omitted by blackbox elaboration (comma-separated,
repo-relative); they cannot replace any manifest module. Materialized kit inventories remain authoritative
for a run; source-only programmes retain their explicit adoption hold.
"""
import hashlib
import json
from functools import lru_cache
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = Path('rtl/dsrom_sys/s81_dv/slice')


def bind_defines():
    """the die bind's +define set (port_bind.json defines), e.g. cap14 OT_S81SL_KV_TRANSPORT selects xrt1/xrt3:
    OT_S81_SELECTED_DEFINES=A,B,... (TOKc-S81 10-22).  A missing or empty list stops (12-25): it used to count as "no defines", so real
    register cycles (vp SRAMREG, CFX) were scheduled as 0 without a word.  The word none = really no defines (tests, the unbound RTL)."""
    v = os.environ.get('OT_S81_SELECTED_DEFINES', '').strip()
    names = {d.strip() for d in v.split(',') if d.strip()}
    if not names:
        raise ValueError('OT_S81_SELECTED_DEFINES is not set: give the define list of the as-built manifest, or none')
    if 'none' in names:
        if names != {'none'}:
            raise ValueError('OT_S81_SELECTED_DEFINES: none cannot be combined with other names')
        return set()
    return names


@lru_cache(maxsize=8)
def _names_in(files):
    out = set()
    for f in files:
        text = re.sub(r'/\*.*?\*/|//[^\n]*', '', Path(f).read_text(errors='replace'), flags=re.S)
        out.update(re.findall(r'`(?:ifdef|ifndef|elsif)\s+(\w+)', text))
        out.update(re.findall(r'`(\w+)', text))
    return frozenset(out)


COMPILER_DEFINES = frozenset({'SVCQ_ENG_FG3'})       # read by dv_layer_compile itself (engine calendar), by no RTL of today


def check_defines_are_read(defines, root):
    """stop on a name no RTL source reads: a misspelt or retired define would be scheduled as if it did nothing.  Benches do not count."""
    files = tuple(sorted(str(f) for d in ('rtl', 'physical/die_plan/s81/bind') for e in ('*.sv', '*.v', '*.svh', '*.vh')
                         for f in (Path(root) / d).rglob(e)
                         if f.is_file() and f.stat().st_size < 4_000_000 and not f.name.startswith('tb_')))
    names = {re.sub(r'^(?:-D|\+define\+)', '', d).split('=', 1)[0] for d in defines}
    unknown = sorted(names - COMPILER_DEFINES - _names_in(files)) if names else []
    if unknown:
        raise ValueError('OT_S81_SELECTED_DEFINES names defines no source reads: ' + ', '.join(unknown))


def preprocess(text, defines=None):
    """resolve `ifdef / `ifndef / `elsif / `else / `endif with the bind defines (no macro expansion)"""
    defines = bind_defines() if defines is None else defines
    out, stack = [], []          # stack of (parent_active, this_branch_taken, active)
    for line in text.split('\n'):
        m = re.match(r'\s*`(ifdef|ifndef|elsif|else|endif)\b\s*(\w*)', line)
        active = all(a for _, _, a in stack)
        if not m:
            if active:
                out.append(line)
            continue
        kw, name = m.groups()
        if kw in ('ifdef', 'ifndef'):
            c = (name in defines) == (kw == 'ifdef')
            stack.append((active, c, c))
        elif kw == 'elsif':
            pa, taken, _ = stack.pop(); c = (not taken) and name in defines
            stack.append((pa, taken or c, c))
        elif kw == 'else':
            pa, taken, _ = stack.pop(); stack.append((pa, True, not taken))
        else:
            stack.pop()
    return '\n'.join(out)


@lru_cache(maxsize=8)
def _manifest_index(root, signature, prefer, files):
    # Signature includes source mtimes/sizes: a changed source never reuses a
    # stale module-definition inventory within a compiler process.
    sys_path = str(Path(__file__).resolve().parents[2] / 'die_plan')
    import sys
    if sys_path not in sys.path:
        sys.path.insert(0, sys_path)
    import bind_elab
    return bind_elab.module_index([], list(files), root)


def manifest_selection(source_root, name):
    """Use the binder's exact file/preference precedence, without default RTL fallback."""
    source_root = source_root.resolve()
    path = Path(name)
    path = path if path.is_absolute() else source_root / path
    path = path.resolve()
    if not path.is_relative_to(source_root):
        raise ValueError('selected source manifest is outside source root')
    ab = json.loads(path.read_text())
    if (path.parent / ab.get('base', '.')).resolve() != source_root:
        raise ValueError('selected source manifest base differs from source root')
    def checked(value):
        item = Path(value)
        if item.is_absolute() or '..' in item.parts:
            raise ValueError('selected source manifest paths must be repo-relative: ' + value)
        item = source_root / item
        if not item.exists() or not item.resolve().is_relative_to(source_root):
            raise ValueError('selected source manifest input absent/outside root: ' + value)
        return str(item)
    files = tuple(dict.fromkeys(checked(f) for f in ab.get('files', [])))
    if not files:
        raise ValueError('selected source manifest has no explicit files')
    # Blackboxed hard leaves need their implementation children for compiler
    # timing. The caller must name those files explicitly; never search a
    # default RTL tree or let an extension replace a manifest-selected module.
    extra_names = [f for f in os.environ.get('OT_S81_SELECTED_CHILD_FILES', '').split(',') if f]
    extras = tuple(checked(f) for f in extra_names)
    prefer = tuple(checked(f) for f in ab.get('prefer', []))
    if ab.get('rtl_roots'):
        raise ValueError('selected source manifest requires explicit files, not search roots')
    actual = bind_defines()
    if actual != set(ab.get('defines', [])):
        raise ValueError('selected source defines differ from as-built manifest')
    signature = tuple((f, Path(f).stat().st_size, Path(f).stat().st_mtime_ns) for f in files)
    idx = _manifest_index(str(source_root), signature, prefer, files)
    if extras:
        extra_signature = tuple((f, Path(f).stat().st_size, Path(f).stat().st_mtime_ns) for f in extras)
        extra_index = _manifest_index(str(source_root), extra_signature, (), extras)
        overlap = {m for m, paths in extra_index.items() if m in idx and set(paths) - set(idx[m])}
        if overlap:
            raise ValueError('selected child files override manifest modules: ' + ', '.join(sorted(overlap)))
        idx = {**extra_index, **idx}
    return path, ab, idx, prefer


XFIN_ENG = ('OT_S81DV_EOQ', 'OT_S81DV_ECQ', 'OT_S81DV_EJQ')     # later ENG totals e_*; rb_* unchanged
XFIN_ENG_CYCLES = dict(OT_S81DV_EJQ=2)     # EOQ and ECQ: one cycle each; EJQ (registered ENG inject): two
XFIN_ALL = ('OT_S81DV_DLQ',)                    # one more cycle on rstd, the ENG totals and the finish faults
XFIN_FREE = ('OT_S81DV_EOR', 'OT_S81DV_RSTQ', 'OT_S81DV_RSTQ6')     # known, no cycle on an output (ot_s81dv_norm.sv header of EOR / RSTQ)


def bare_names(defines):
    return {re.sub(r'^(?:-D|\+define\+)', '', d) for d in defines}


def xfin_stage_counts(defines):
    """{'DLV': n, 'RLV': n, 'FLV': n} of the bare defines OT_S81DV_XF_DLV<n> (stages to the finish cores), OT_S81DV_XF_RLV<n> (stages back) and
    OT_S81DV_XF_FLV<n> (stages on the cores' fault lines),
    1..8, None = absent.  Any other spelling, two values, a mutant or an unpriced finish-core define is refused, never priced as 0."""
    names = {n for n in bare_names(defines) if n.startswith('OT_S81DV_')}
    mutants = sorted(n for n in names if n.startswith('OT_S81DV_MUT_'))
    if mutants:
        raise ValueError('xfin mutant defines are test-only: ' + ', '.join(mutants))
    out = {}
    for fam in ('DLV', 'RLV', 'FLV'):
        pre = 'OT_S81DV_XF_' + fam
        got = sorted(n for n in names if n.startswith(pre))
        if got and (len(got) != 1 or not re.fullmatch('[1-8]', got[0][len(pre):])):
            raise ValueError(f'need exactly one of {pre}1 .. {fam}8, got ' + ', '.join(got))
        out[fam] = int(got[0][len(pre):]) if got else None
        names -= set(got)
    other = sorted(names - set(XFIN_ENG + XFIN_ALL + XFIN_FREE))
    if other:
        raise ValueError('finish core defines without a cycle price: ' + ', '.join(other))
    return out


def xfin_delivery_contract(source_root, manifest, bound_rtl=None):
    """Resolve added NORM and ENG finish delivery cycles from selected source.

    DLV = 1..8 (0 = the retired form) is the literal parameter or the define OT_S81DV_XF_DLV<n>, RLV = 0..8 the define OT_S81DV_XF_RLV<n>,
    die-wide or in the plan rows (bound_type_defines).  delivery_cycles = DLV + RLV (+ 1 for OT_S81DV_DLQ): rstd and the ENG totals leave by that count, the finish
    faults without RLV and with FLV = 0..8 of OT_S81DV_XF_FLV<n> (fault_cycles = DLV + FLV; ECQ moves them one more in ENG mode only, not included).  eng_extra_cycles = one each for OT_S81DV_EOQ and OT_S81DV_ECQ and two for OT_S81DV_EJQ, on the ENG totals only.
    All slices must agree: the norm results of the 16 slices share one static ring calendar, so a row that differs is a fault."""
    source_root = Path(source_root).resolve()
    _path, asbuilt, index, prefer = manifest_selection(source_root, manifest)
    import bind_elab                     # its directory is on the path once the manifest is indexed

    module = 'ot_s81dv_xfin'
    picked, ambiguous = bind_elab.pick(index, module, prefer)
    if not picked or ambiguous:
        raise ValueError('selected xfin source is missing or ambiguous')
    path = Path(picked)
    raw = path.read_text()
    bare = bare_names(asbuilt.get('defines', []))
    own = {k: bare_names(v) for k, v in sorted(bound_defines_by_slice().items())}
    wide = xfin_stage_counts(bare)
    counts = {k: xfin_stage_counts(v) for k, v in own.items()}

    def common(what, by):
        """the one value of all slices; None = set nowhere"""
        if len(set(by.values())) > 1:
            raise ValueError(f'{what} differs between the slices: ' + ', '.join(f'{k} {v}' for k, v in by.items()))
        return next(iter(by.values()), None)

    def has_form(name):
        if not re.search(r'`(?:ifdef|elsif)\s+' + name + r'\b', raw):
            raise ValueError(f'{name} is set but the selected xfin source has no such form')
    extra = {}
    for name in XFIN_ENG + XFIN_ALL:
        extra[name] = int(name in bare or bool(common(name, {k: name in v for k, v in own.items()})))
        if extra[name]:
            has_form(name)
    eng, dlq = (sum(extra[n] * XFIN_ENG_CYCLES.get(n, 1) for n in names) for names in (XFIN_ENG, XFIN_ALL))
    clean = preprocess(re.sub(r'/\*.*?\*/|//[^\n]*', '', raw, flags=re.S), bare)
    match = re.search(r'\bmodule\s+' + module + r'\b(.*?)(?=\bendmodule\b)', clean, re.S)
    if not match:
        raise ValueError('selected xfin source does not contain its module')
    defaults = re.findall(r'\bparameter\s+(?:integer\s+)?DLV\s*=\s*(\d+)\b', match[1])
    if len(defaults) > 1 or (not defaults and re.search(r'\bDLV\b', match[1])):
        raise ValueError('selected xfin DLV is not a single literal parameter')
    default = int(defaults[0]) if defaults else 0
    cycles = set()
    if bound_rtl is not None:
        instances = re.compile(r'\b' + module + r'\s*(?:#\s*\(([^;]*?)\)\s*)?(\w+)\s*\(')
        for file in sorted(Path(bound_rtl).glob('*_C*.sv')):
            text = re.sub(r'/\*.*?\*/|//[^\n]*', '', file.read_text(), flags=re.S)
            for override, _instance in instances.findall(text):
                explicit = re.search(r'\.DLV\s*\(\s*([^()]*)\s*\)', override)
                if explicit and (wide['DLV'] or any(c['DLV'] for c in counts.values())):
                    raise ValueError('xfin DLV is set by an instance override and by OT_S81DV_XF_DLV<n>: ' + str(file))
                value = explicit[1].strip() if explicit else str(default)
                if not value.isdigit():
                    raise ValueError('xfin DLV override is not an integer literal in '+str(file))
                cycles.add(int(value))
    if len(cycles) > 1 or not (cycles or {default}) <= set(range(9)):
        raise ValueError('unsupported mixed instance overrides or xfin DLV outside 0..8')
    base = next(iter(cycles or {default}))
    stages = {}
    for fam, default in (('DLV', base), ('RLV', 0), ('FLV', 0)):
        every = default if wide[fam] is None else wide[fam]
        stages[fam] = common(f'OT_S81DV_XF_{fam}<n>', {k: every if c[fam] is None else c[fam] for k, c in counts.items()}) if counts else every
        for n in sorted({wide[fam], *(c[fam] for c in counts.values())} - {None}):
            if (fam, n) != ('DLV', 1):
                has_form(f'OT_S81DV_XF_{fam}{n}')
    return dict(delivery_cycles=stages['DLV'] + stages['RLV'] + dlq, fault_cycles=stages['DLV'] + stages['FLV'] + dlq, eng_extra_cycles=eng, fault_stages=stages['FLV'],
                source=str(path.relative_to(source_root)),
                source_sha256=hashlib.sha256(path.read_bytes()).hexdigest())


XS_PIPE_RE = re.compile(r'^OT_S81SL_XS_(XBPIPE|RDHOP)(.*)$')


def xs_pipe_counts(defines):
    """(A, H) of OT_S81SL_XS_XBPIPE<A> / OT_S81SL_XS_RDHOP<H>, 1..6 each, 0 = absent (lane XS4-RTL 12-25).  Both x streamers read
    the same names and add A + H + 2 output edges (NARROW: A + H + 10).  Any other spelling is refused, never priced as 0."""
    got = {'XBPIPE': [], 'RDHOP': []}
    for d in sorted({re.sub(r'^(?:-D|\+define\+)', '', d) for d in defines}):
        m = XS_PIPE_RE.match(d)
        if m:
            got[m[1]].append(m[2])
    for k, v in got.items():
        if v and (len(v) != 1 or not re.fullmatch('[1-6]', v[0])):
            raise ValueError(f'need exactly one of OT_S81SL_XS_{k}1 .. {k}6, got ' + ', '.join(f'OT_S81SL_XS_{k}{x}' for x in v))
    a, h = (int(v[0]) if v else 0 for v in (got['XBPIPE'], got['RDHOP']))
    return a, h


def xs_gather_relay(defines):
    """1 when OT_S81SL_XS_GREL1 is set (C1X 12-30: one register on every input of ot_s81sl_xs4 = 1 further output edge), else 0.
    Any other OT_S81SL_XS_GREL spelling is refused, never priced as 0."""
    got = sorted({n for n in (re.sub(r'^(?:-D|\+define\+)', '', d) for d in defines) if n.startswith('OT_S81SL_XS_GREL')})
    if got and got != ['OT_S81SL_XS_GREL1']:
        raise ValueError('need exactly OT_S81SL_XS_GREL1, got ' + ', '.join(got))
    return len(got)


def bound_defines_by_slice(bound_dir=None):
    """{slice instance: its plan row's own verilog_defines} (partition s_<col><tier>_C -> u_s_<col><tier>), from the plan the bind names in
    provenance_bind.json (OT_BOUND_DATA) or OT_S81_TYPE_DEFINES_PLAN; {} without either.  The as-built manifest holds only die-wide
    defines, so without this a stage count set in one row would be scheduled as 0 extra edges.  A named plan that is absent fails, and so does
    one whose bytes are not those of the bind (provenance plan_sha256; also for OT_S81_TYPE_DEFINES_PLAN when a bind is given): a plan
    edited after the bind, or a file of the same name in another tree, would price another netlist."""
    env = os.environ.get('OT_S81_TYPE_DEFINES_PLAN')
    bound_dir = bound_dir or os.environ.get('OT_BOUND_DATA')
    prov = Path(bound_dir) / 'provenance_bind.json' if bound_dir else None
    rec = json.loads(prov.read_text()).get('provenance', {}) if prov is not None and prov.exists() else {}
    rel = rec.get('plan')
    if env:
        cands = [Path(env)]
    elif not rel:
        return {}
    else:
        cands = [Path(rel)] if Path(rel).is_absolute() else [a / rel for a in (*Path(bound_dir).resolve().parents, ROOT)]
    texts = {c: c.read_bytes() for c in cands if c.is_file()}
    if not texts:
        raise ValueError(f'plan of the bind not found for the per-type defines: {cands[0]} (set OT_S81_TYPE_DEFINES_PLAN)')
    if rel:
        want = rec.get('plan_sha256')
        if not want:
            raise ValueError(f'{prov} names a plan without plan_sha256: the per-type defines of the bind cannot be checked')
        same = [c for c, b in texts.items() if hashlib.sha256(b).hexdigest() == want]
        if not same:
            raise ValueError(f'plan {next(iter(texts))} is not the plan of the bind (plan_sha256 {want[:12]}): edited after the bind?')
        return _type_defines_index(texts[same[0]])
    return _type_defines_index(next(iter(texts.values())))


def bound_type_defines(slice_inst, bound_dir=None):
    """the plan row's own verilog_defines of one slice; () without a named plan (bound_defines_by_slice)."""
    return bound_defines_by_slice(bound_dir).get(slice_inst, ())


@lru_cache(maxsize=4)
def _type_defines_index(text):
    plan = json.loads(text)
    types = plan.get('partition_types') or {}
    out = {}
    for part in plan.get('partitions') or []:
        m = re.match(r'^(s_[0-7][NS])_C$', part.get('name', ''))
        if m:
            out['u_' + m[1]] = tuple(types.get(part.get('type'), {}).get('verilog_defines') or ())
    return out


def bound_selected_masters(bound_dir=None):
    """{instance: master} the strict bind SELECTED for each slice (asbuilt_sources.json selected_parameter_overrides:
    selected_source = <hash>_<module>.sv).  The bound die netlist may still name a retired master (iq_w3, sukv_raw512_w3);
    the as-built source is the selected one (ot_s81sl_slice_w3), so slice membership comes from the bind, not a module list."""
    bound_dir = bound_dir or os.environ.get('OT_BOUND_DATA')
    f = Path(bound_dir) / 'asbuilt_sources.json' if bound_dir else None
    if f is None or not f.exists():
        return {}
    out = {}
    for e in json.loads(f.read_text()).get('selected_parameter_overrides', []):
        m = re.match(r'(?:[0-9a-f]{12}_)?(ot_s81sl_slice\w*)\.sv$', os.path.basename(e.get('selected_source') or ''))
        if m and str(e.get('master', '')).startswith('ot_s81sl_slice') and e.get('instance'):
            out[e['instance']] = m.group(1)
    return out


def resolve(die, slice_inst, source_root=None):
    explicit = source_root is not None or bool(os.environ.get('OT_S81_SELECTED_SOURCE_ROOT'))
    source_root = Path(source_root or os.environ.get('OT_S81_SELECTED_SOURCE_ROOT') or ROOT)
    sources = {}
    chain = []
    resolved_paths = {}
    manifest = os.environ.get('OT_S81_SELECTED_ASBUILT_MANIFEST')
    selection = manifest_selection(source_root, manifest) if manifest else None
    selected_defines = set(selection[1].get('defines', [])) if selection else None
    if selection:
        sources[str(selection[0].relative_to(source_root))] = hashlib.sha256(selection[0].read_bytes()).hexdigest()

    def body(master):
        if selection:
            import bind_elab
            picked, ambiguous = bind_elab.pick(selection[2], master, selection[3])
            if not picked or ambiguous:
                raise ValueError('selected as-built master missing/ambiguous: ' + master)
            paths = [Path(picked)]
        else:
            paths = list((source_root / BASE).rglob(master + '.sv'))
        if not paths and not selection:
            # Selected wrappers such as xr1/xrt1 can be real module definitions
            # in their family's source file. Resolve the definition, never a
            # similarly named candidate or a presumed compatible alias.
            definition = re.compile(r'\bmodule\s+' + re.escape(master) + r'\b')
            paths = [p for p in (source_root / 'rtl/dsrom_sys/s81_dv').rglob('*.sv')
                     if definition.search(re.sub(r'/\*.*?\*/|//[^\n]*', '', p.read_text(), flags=re.S))]
        if len(paths) != 1:
            raise ValueError('selected slice master needs one explicit source definition: ' + master)
        path = paths[0]
        raw = path.read_text()
        resolved_paths[master] = str(path.relative_to(source_root))
        sources[str(path.relative_to(source_root))] = hashlib.sha256(path.read_bytes()).hexdigest()
        clean = preprocess(re.sub(r'/\*.*?\*/|//[^\n]*', '', raw, flags=re.S), selected_defines)
        match = re.search(r'\bmodule\s+' + re.escape(master) + r'\b(.*?)\bendmodule\b', clean, re.S)
        if not match:
            raise ValueError('selected source does not define master ' + master)
        return match[1]

    def child(text, name):
        match = re.search(r'(?m)^\s*(ot_[A-Za-z0-9_]+)\s*(?:#\s*\([^;]*?\)\s*)?' + re.escape(name) + r'\s*\(', text, re.S)
        return match[1] if match else None

    master = die.inst[slice_inst]['master']
    selected_master = bound_selected_masters().get(slice_inst)
    if selected_master and selected_master != master:
        master = selected_master
    hb = re.search(r'\.HB\(\s*(\d+)\s*\)', die.inst[slice_inst].get('params', ''))
    hb = int(hb.group(1)) if hb else None
    seen = set()
    while True:
        if master in seen:
            raise ValueError('recursive slice wrapper ' + master)
        seen.add(master)
        try:
            text = body(master)
        except ValueError as e:
            raise ValueError(f'slice {slice_inst} (die master {die.inst[slice_inst]["master"]}, bound master {master}): {e}') from e
        default_hb = re.search(r'parameter\s+integer\s+HB\s*=\s*(\d+)', text)
        if hb is None and default_hb:
            hb = int(default_hb.group(1))
        chain.append(master)
        xg = child(text, 'u_xg')
        if xg:
            break
        # instance names: u_<x> or the bare wrapper core `u` (ot_s81sl_slice_lepw: `ot_s81sl_slice_lep #(...) u (...)`)
        nested = re.findall(r'(?m)^\s*(ot_s81sl_slice[A-Za-z0-9_]*)\s*(?:#\s*\([^;]*?\)\s*)?(u(?:_[A-Za-z0-9_]+)?)\s*\(', text, re.S)
        # generate branches may instantiate the same child master more than once (lep: u_sl in both HOST_EN arms)
        masters = sorted({m for m, _ in nested})
        if len(masters) != 1:
            raise ValueError('selected slice wrapper child is ambiguous: ' + master)
        master = masters[0]
    cap = child(text, 'u_cap')
    if cap is None:
        raise ValueError('selected source CAP instance is unresolved')
    xr = child(text, 'u_xr')
    xr_options = set(re.findall(r'\b(ot_s81sl_xr[0-9t]*)\s+u_xr\s*\(', text))
    if len(xr_options) > 1:
        if xr_options not in ({'ot_s81sl_xr1', 'ot_s81sl_xr3'}, {'ot_s81sl_xrt1', 'ot_s81sl_xrt3'}) or hb is None:
            raise ValueError('selected XR generate branch requires explicit HB binding')
        xr = next(x for x in xr_options if x.endswith('3' if hb != 0 else '1'))
    if xr is None:
        raise ValueError('selected source XR instance is unresolved')
    # S81-PLAN-1 11-10: the selected XRT landing form (RING_LAND 1 = +1 edge on every V-CTL; 0 / 2 = 0 edges), from the
    # u_xr parameter override or, absent one, the selected defines (OT_S81SL_XRT_RFJ -> 2, OT_S81SL_XRT_RLAND -> 1, else 0)
    xr_ring_land = None
    if xr.startswith('ot_s81sl_xrt'):
        ov = set(re.findall(r'\b' + re.escape(xr) + r'\s*#\s*\(([^;]*?)\)\s*u_xr\s*\(', text, re.S))
        vals = {int(m) for o in ov for m in re.findall(r'\.RING_LAND\s*\(\s*(\d+)\s*\)', o)}
        if any(not re.search(r'\.RING_LAND\s*\(', o) for o in ov) or not ov:
            d = selected_defines or set()
            vals.add(2 if 'OT_S81SL_XRT_RFJ' in d else (1 if 'OT_S81SL_XRT_RLAND' in d else 0))
        if len(vals) != 1:
            raise ValueError(f'selected XRT ring landing form is ambiguous: {sorted(vals)}')
        xr_ring_land = vals.pop()
    before = set(sources)
    body(xr)
    xr_paths = set(sources) - before
    if len(xr_paths) != 1:
        raise ValueError('selected XR source file is unresolved')
    xr_path = xr_paths.pop()
    xg_text = body(xg)
    streamer = child(xg_text, 'u_s')
    ring = child(xg_text, 'u_r')
    if streamer not in ('ot_s81sl_xs', 'ot_s81sl_xs4') or ring is None:
        raise ValueError('selected source streamer/ring pair is unresolved: ' + xg)
    unelaborated = {}
    for child_master in (streamer, ring, cap):
        try:
            body(child_master)
        except ValueError as e:
            if child_master in (streamer, ring) and streamer != 'ot_s81sl_xs4' and selection:
                # the bind keeps this slice's plain x streamer / ring stop (xg children) outside the as-built (hard-leaf slice such as iq_w3 ->
                # ot_s81sl_slice_w3): the timing contract reads only the XR transport and CAP, both resolved above.
                # Recorded, never a silent pass; an xs4 streamer still needs its capture-stage receipt.
                unelaborated[child_master] = str(e)
                continue
            raise ValueError(f'slice {slice_inst} (bound master chain {chain}, xg {xg}): real gap, the as-built has no '
                             f'definition of {child_master}: {e}') from e
    added = 0
    added_out = 0
    # the x streamer's stages come from the die-wide defines plus the slice's own plan row
    xs_defines = set(bind_defines() if selected_defines is None else selected_defines) | {
        d for d in bound_type_defines(slice_inst) if d.startswith('OT_S81SL_XS')}
    pipe_a, pipe_h = xs_pipe_counts(xs_defines)
    grel = xs_gather_relay(xs_defines)
    if grel and streamer != 'ot_s81sl_xs4':
        raise ValueError(f'OT_S81SL_XS_GREL1 is set but the selected x streamer {streamer} has no gather relay stage')
    if streamer == 'ot_s81sl_xs4':
        # capture-stage receipts: XS4 sources whose streamer capture adds exactly ONE edge.
        #   974ec6f3 = the native xs4 (xg5 lineage ab6b3f7b4), capture stage measured.
        #   50485a59 = the G9 GEN-selected physical xs4 (bind rtl_extra 8a495768, S81-FIX2/XG 5feb5dc07 + ELEM-XFV):
        #     974ec6f3 plus kept same-D/same-enable/same-edge register copies only (act_g, hb_q1 -> hbk_o, wps0,
        #     keep_hierarchy bdec predecode = combinational) for native fanout <= 32; no register stage added on any
        #     path (diff-reviewed TOKc-S81 10-22: every new reg is loaded on the same edge/enable as the reg it copies).
        #   0e49aefd = 50485a59 plus the default-empty simulation INSTANCE
        #     filename prefix (980f1ce54). SYNTHESIS ROM expansion and capture
        #     stage are unchanged; native seven-ROM/default lockstep and
        #     distinct-slice/wrong-prefix controls are retained under
        #     results/rtl/s81_xs_image_prefix_2038. This does not qualify a
        #     BF profile, global source calendar or selected manifest.
        #   2710712d = 0e49aefd with the xs4_ctl payload / stream-head copies loading every edge instead of under the
        #     rh/rx reset-hold enables (S81-TYPES-7-LEC J3, LEC class constant-after-load).  No register added or
        #     removed, capture stage unchanged: tools/s81_slice/xs4_equiv.sh (xs4 = main xs one edge later on every
        #     output, in-flight reset included) 21/21 PASS, mutants caught; logs results/rtl/s81_xs4_everyedge_1108.
        known = {'974ec6f3e0ca8deb84d6690c03f10035213b6a3bc94ff178edeb9549f29b9ca9',
                 '50485a59b26517eb34e2ae4c0918f8480ae0c5e0c96f6246b93c30c6b7970808',
                 '0e49aefdedcc41a1cb571c21cad73f247c2d97a7904799027af1373b16a920e1',
                 '2710712dd9d163b93f222e09db23ae89fb675e25454d2fc45981d149d97aa75c'}
        source_sha = sources[resolved_paths[streamer]]
        # Vectorized write mux, default mode only. Exact source passed all 21
        # xs4_equiv.sh cases with the one-edge reference (E8 oth-ubuntu-3043416-1795697631).
        #   9af69351 = 560fdc50 plus the opt-in OT_S81SL_XS4_RDQ macro read landing pair (lane DSDV 12-05: +2 OUTPUT
        #     edges when defined, not a capture edge).  Default mode: the same 21 xs4_equiv.sh cases PASS with the
        #     one-edge reference (epyc7 DSDV/bench2/default).  With OT_S81SL_XS4_RDQ the same source is main xs with
        #     every output 3 edges later (xs4_equiv.sh rdq 21/21 against a 3-edge relay, mutrdq caught): the capture
        #     edge stays 1 and the 2 read-landing edges are returned as streamer_added_output_edges, which the
        #     calendar consumers add to the common shift D of every x phase of that slice.  RDQ with WREG or a
        #     mutant stays refused (rdqw is benched but not priced).
        #   11a33186 = main 3043ae3e429 (HOPS) plus the opt-in OT_S81SL_XS4_NARROW column-node form (lane
        #     S81-XG-NARROW 12-08).  Default mode: xs4_equiv.sh 21/21 with the one-edge reference.  NARROW: 21/21 against
        #     an 11 + H + K edge relay (RHOP = H, PHOP = K), mutnsel / mutnwr / mutnphop caught: capture edge 1, +10 + H + K
        #     output edges (RDQ: 2 + H + K).  NARROW with RDQ is refused.
        #   e4abe482 = 11a33186 plus the opt-in OT_S81SL_XS4_XOUT1..4 output relay (S81-DSDV-OUTLINE 12-17).  Bench runs of this
        #     exact source (lane IQ-LEPW 12-25, tools/s81_slice/xs4_equiv.sh): default 22/22, narrow / narrowh / rdq / hops 21/21,
        #     xout1 / xout4 22/22, negative controls mutnsel mutnwr mutrdq mutphop mutxout4 mutfrst4 detected.  XOUTn: +n output
        #     edges in the default form.  Not benched, so refused: XOUT2, XOUT3, the numeric spelling, XOUT with NARROW or RDQ.
        xout_sha = 'e4abe48244d7f68f239766212f6c4e98fd255eab30350be3dbb11db890295ccf'
        #   20c489e0 = e4abe482 plus the bare plan-row defines OT_S81SL_XS_XBPIPE<A> / RDHOP<H>, 1..6 (lane XS4-RTL 12-25): RDQ + PHOP = A,
        #     RHOP = H, mask carried as 8 bits; +2 + A + H output edges (NARROW: +10 + A + H).  Preprocessed text without them equal to
        #     e4abe482 in 8 define sets.  xs4_equiv.sh on this source: the e4abe482 list above, pipe / pipen for A = 1..6 and
        #     several (A, H), controls pipeerr / pipeshort / pipebank / pipenerr / pipenshort detected.
        #   6a168490 = 6c4c0687 with the NARROW accumulator / hold loops written as 32-bit slices instead of single bits (yosys elaboration
        #     time; lanes IQ-LEPW-KV512 and XS4-RTL 12-25).  Text without NARROW equal to 6c4c0687 in 9 define sets, so its default / RDQ /
        #     HOPS / XOUT / XBPIPE receipts carry over.  NARROW forms: equivalence with e4abe482 and 6c4c0687 proven, xs4_equiv.sh repeated.
        #   0fb74e72 = 6a168490 with the q and BF arrival-table lookups split by table group (kept bfpart / qpart modules; lane XS4-POR
        #     12-27): purely combinational regrouping, no register added or removed, no define read by the new logic.  Repeated on this
        #     source: xs4_equiv.sh default, wreg, rdq, hops, narrow, narrowh, narrowx, xout1, xout4, pipe, pipen PASS; old-vs-new
        #     every-edge lockstep tools/s81_slice/xs4_lockstep.sh default and narrow 39/39.
        #   4ea6a2ee = 6dc0f4ac (0fb74e72 plus the opt-in OT_S81SL_XS4_BANKS split) with cal_v taken from a flop of the calendar reader instead
        #     of the OR over the 75 action bits (PR #1992): no register on any output path, same edges.  xs4_equiv.sh on this source:
        #     default, wreg, rdq, hops, narrow, narrowh, narrowx, xout1, xout4, pipe 4 3, pipen 4 3; xs4_lockstep.sh 39/39 in 6 forms.
        #   4e512039 = 4ea6a2ee plus the opt-in OT_S81SL_XS_GREL1 (C1X 12-30): one register on every input (gather, issuer, reset), so every
        #     output is one edge later: +1 output edge.  The same xs4_equiv.sh list without it; grel and grelp 4 3 21/21 against a relay one
        #     edge longer, controls grelerr / grelbit / grelskip detected.
        pipe_shas = ('6c4c06874f47ab0496be2297a890b77ea8466165133eb94ba38b8e243141cefc',
                     '6a168490d6634dd09f2ea54dcfcb2e6894e0fde526a3b53bff31e80e2347e75c',
                     '0fb74e72b39d5ffa1063aec4dfe1254088f0d7a32e1cba46d938a3d6de75d39f',
                     '4ea6a2eec3fe0200803dfd3b4bd7b2cecdc0d1e0f65714ab0e6c3798e7e98eb4',
                     '4e5120390b1d4597350c5a32c28f63c6e9ff5880482613a86072023120cccc56')
        grel_shas = ('4e5120390b1d4597350c5a32c28f63c6e9ff5880482613a86072023120cccc56',)
        narrow_shas = ('11a331863575ccdd21d766089edd84545dafaef9cd928bdefde8320cb4f2fb39', xout_sha, *pipe_shas)
        #   XOUT3 with NARROW (C1X-A 12-30, the c1x t8 cure): xs4_equiv.sh narrowx / mutnxout / mutnxerr with XO=3 on these exact
        #     sources: narrowx 22/22 against main ot_s81sl_xs behind a 10 + 3 edge relay, both controls caught (epyc14 C1X-A/x3eq).
        xout3_shas = ('0fb74e72b39d5ffa1063aec4dfe1254088f0d7a32e1cba46d938a3d6de75d39f',
                      '4e5120390b1d4597350c5a32c28f63c6e9ff5880482613a86072023120cccc56')
        if source_sha in ('560fdc504a2fc14a69fb41523157cabd861a558c5d11e3a6d9d5dfd1c32fd080',
                          '9af69351061670f790651f0bb729a4dea1b71a98641191ef29f3ba29e5dcb5e9', *narrow_shas):
            defines = xs_defines
            # An ifdef is active whenever defined, including NAME=0 or a nonnumeric value.
            unsupported = sorted({mode for d in defines for mode in re.findall(
                r'(?:\b|(?<=-D))OT_S81SL_(?:XS4_WREG|XS(?:4)?_MUT_\w+)\b', d)})
            if unsupported:
                raise ValueError('default-only XS4 capture-stage receipt excludes ' + ', '.join(unsupported))
            # RHOP / PHOP (S81-STAGES 12-08; RDQ and NARROW only): H + K further output edges, a missing define counts 0
            hop_edges = 0
            for hn in ('RHOP', 'PHOP'):
                for d in defines:
                    for hm in re.finditer(r'(?:\b|(?<=-D)|(?<=\+define\+))OT_S81SL_XS4_' + hn + r'(?:=(\w+))?', d):
                        if hm.group(1) is None or not hm.group(1).isdigit():
                            raise ValueError('OT_S81SL_XS4_' + hn + ' needs a numeric value')
                        hop_edges += int(hm.group(1))
            rdq = any(re.search(r'(?:\b|(?<=-D))OT_S81SL_XS4_RDQ\b', d) for d in defines)
            narrow = any(re.search(r'(?:\b|(?<=-D))OT_S81SL_XS4_NARROW\b', d) for d in defines)
            if pipe_a or pipe_h:
                if source_sha not in pipe_shas:
                    raise ValueError('OT_S81SL_XS_XBPIPE / RDHOP is set but the selected XS4 source has no such stages')
                if any(re.search(r'OT_S81SL_XS4_[RP]HOP', d) for d in defines):
                    raise ValueError('OT_S81SL_XS_XBPIPE / RDHOP excludes OT_S81SL_XS4_RHOP / PHOP')
                if not (pipe_a or rdq or narrow):
                    raise ValueError('OT_S81SL_XS_RDHOP needs OT_S81SL_XS_XBPIPE, OT_S81SL_XS4_RDQ or OT_S81SL_XS4_NARROW')
                hop_edges = pipe_a + pipe_h
                rdq = rdq or not narrow
            if any(re.search(r'(?:\b|(?<=-D))OT_S81SL_XS4_NARROW\b', d) for d in defines):
                if source_sha not in narrow_shas:
                    raise ValueError('OT_S81SL_XS4_NARROW is set but the selected XS4 source has no NARROW form')
                if rdq:
                    raise ValueError('OT_S81SL_XS4_NARROW excludes OT_S81SL_XS4_RDQ')
                added_out = 10 + hop_edges
            elif rdq:
                if source_sha not in ('9af69351061670f790651f0bb729a4dea1b71a98641191ef29f3ba29e5dcb5e9', *narrow_shas):
                    raise ValueError('OT_S81SL_XS4_RDQ is set but the selected XS4 source has no RDQ stage')
                added_out = 2 + hop_edges
            xout = sorted({m for d in defines for m in re.findall(r'(?:\b|(?<=-D))OT_S81SL_XS4_XOUT\w*(?:=\w*)?', d)})
            if xout:
                if source_sha not in (xout_sha, *pipe_shas):
                    raise ValueError('OT_S81SL_XS4_XOUT is set but the selected XS4 source has no XOUT form')
                # XS4-RTL 12-25: NARROW with XOUT2 and no hops, sources 6a168490 / 0fb74e72 only (xs4_equiv.sh narrowx, 21 cases)
                narrow_out = narrow and not hop_edges and (
                    (source_sha in pipe_shas[1:] and xout == ['OT_S81SL_XS4_XOUT2'])
                    or (source_sha in xout3_shas and xout == ['OT_S81SL_XS4_XOUT3']))
                if not narrow_out and (added_out or hop_edges or xout not in (['OT_S81SL_XS4_XOUT1'], ['OT_S81SL_XS4_XOUT4'])):
                    raise ValueError('no bench receipt for this XS4 output relay form: ' + ', '.join(xout))
                added_out += int(xout[0][-1])
            if grel:
                if source_sha not in grel_shas:
                    raise ValueError('OT_S81SL_XS_GREL1 is set but the selected XS4 source has no gather relay stage')
                if narrow or xout:
                    raise ValueError('no bench receipt for OT_S81SL_XS_GREL1 with NARROW or XOUT')
                added_out += grel
        elif source_sha not in known:
            raise ValueError('changed XS4 source has no matching capture-stage receipt')
        added = 1
    if streamer == 'ot_s81sl_xs' and streamer not in unelaborated:
        # XBPIPE (lane IQ-LEPW 12-24, 1..6 and RDHOP lane XS4-RTL 12-25): register stages around the x-buffer macros of ot_s81sl_xs;
        # every output is A + 2 + H edges later, no capture edge (tools/s81_slice/xs_xbpipe.sh).  Mutant defines are refused.
        mutants = sorted(n for n in (re.sub(r'^(?:-D|\+define\+)', '', d) for d in xs_defines) if n.startswith('OT_S81SL_XS_MUT_'))
        if mutants:
            raise ValueError('x streamer mutant defines are test-only: ' + ', '.join(mutants))
        if pipe_h and not pipe_a:
            raise ValueError('OT_S81SL_XS_RDHOP needs OT_S81SL_XS_XBPIPE')
        if pipe_a:
            text = (source_root / resolved_paths[streamer]).read_text()
            for name in [f'OT_S81SL_XS_XBPIPE{pipe_a}'] + ([f'OT_S81SL_XS_RDHOP{pipe_h}'] if pipe_h else []):
                if not re.search(r'`(?:ifdef|elsif)\s+' + name + r'\b', text):
                    raise ValueError(name + ' is set but the selected x streamer source has no XBPIPE form')
            added_out = pipe_a + 2 + pipe_h
    result = dict(schema='opentallas.s81.selected_slice_source.v1', slice=slice_inst,
                die_master=die.inst[slice_inst]['master'], wrapper_chain=chain,
                xg=xg, ring=ring, streamer=streamer, capture=cap,
                xr=xr, xr_source_path=xr_path, xr_ring_land=xr_ring_land,
                selected_hb=hb,
                streamer_added_capture_edges=added, streamer_added_output_edges=added_out,
                streamer_defines=sorted(xs_defines & {d for d in xs_defines if 'OT_S81SL_XS' in d}),
                unelaborated_children=unelaborated, source_sha256=sources,
                source_root=str(source_root), explicit_source_root=explicit, physical_binding_qualified=False,
                qualification='SOURCE RESOLUTION ONLY; exact kit/netlist inventory and runtime clocks remain required')
    if selection:
        result.update(selected_asbuilt_manifest=str(selection[0].relative_to(source_root)),
                      resolved_module_sources=resolved_paths)
    return result
