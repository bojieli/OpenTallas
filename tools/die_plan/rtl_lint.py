#!/usr/bin/env python3
"""Fail before synthesis on implicit nets, unresolved hierarchy or undriven RTL, and on source forms the flow's
yosys frontend mis-elaborates silently (YC1 / YC2 below; YOSYS-CONCAT 10-26).
Runs inside the kit container, using one blackbox liberty view per macro.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path


def config(kit):
    values = {}
    text = (kit / 'config.mk').read_text().replace('\\\n', ' ')
    for key, value in re.findall(r'^[ \t]*(?:override[ \t]+)?export[ \t]+(\w+)[ \t]*[:?]?=[ \t]*(.*?)[ \t]*$', text, re.M):
        values[key] = value.split()
    return values


def script(kit, mount='/work', flatten=None, checkpoint=None):
    cfg = config(kit)
    top = cfg.get('DESIGN_NAME', [])
    sources = cfg.get('VERILOG_FILES', [])
    if len(top) != 1 or not sources:
        raise ValueError('config needs one DESIGN_NAME and nonempty VERILOG_FILES')
    params = cfg.get('VERILOG_TOP_PARAMS', [])
    if len(params) % 2:
        raise ValueError('VERILOG_TOP_PARAMS needs name/value pairs')
    if any(not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_$]*', name) for name in params[::2]):
        raise ValueError('VERILOG_TOP_PARAMS contains an invalid parameter name')
    parameter_args = ''.join(f' -set {name} {value}' for name, value in zip(params[::2], params[1::2]))
    # Standalone chparam derives/replaces the top once. hierarchy -chparam can
    # re-add a deferred module under its existing name (Yosys rtlil.cc assertion).
    parameter_commands = [f'chparam{parameter_args} {top[0]}'] if params else []
    dead_modules = cfg.get("OT_RTL_LINT_DEAD_OUTPUT_MODULES", [])
    if any(not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_$]*", m) or m == top[0] for m in dead_modules):
        raise ValueError("OT_RTL_LINT_DEAD_OUTPUT_MODULES requires native non-top module identifiers")
    # opt_hier propagates only parent-unused/constant signals across selected native
    # modules. Live outputs and check -assert stay intact; hard views are untouched.
    dead_output_commands = ["opt_hier " + " ".join(dead_modules)] if dead_modules else []
    libs, seen = [], set()
    for p in sorted((kit / 'macros').glob('*.lib*'), key=lambda p: ('_tt.lib' not in p.name, p.name)):
        key = re.sub(r'_(tt|ff|ss)\.lib(?:\.gz)?$|\.lib(?:\.gz)?$', '', p.name)
        if key not in seen:
            seen.add(key)
            libs.append(f'read_liberty -lib -ignore_miss_func {mount}/macros/{p.name}')
    # S81-CORE-LAT/QB 10-26: RTL that instantiates a platform cell by name (ot_hdc_cg -> ICGx1_ASAP7_75t_R) failed
    # hierarchy -check (missing module): read the platform SEQ liberty as interface-only cells (-lib), like the macros.
    import glob as _glob
    for _p in sorted(_glob.glob('/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_SEQ_RVT_TT_nldm_*.lib*'))[:1]:
        libs.append(f'read_liberty -lib -ignore_miss_func {_p}')
    # KV-CORES-PV2 10-27: 12.2a1 island ft cells are RTL instances of the platform BUF (BUFx24_ASAP7_75t_R) -> INVBUF too
    for _p in sorted(_glob.glob('/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_INVBUF_RVT_TT_nldm_*.lib*'))[:1]:
        libs.append(f'read_liberty -lib -ignore_miss_func {_p}')
    # QC-A0-KITS 10-27: a mapped-netlist source (a split child carried as its yosys netlist, e.g. rawleaf TIEHIx1)
    # instantiates any platform cell: read EVERY ASAP7 RVT TT liberty as interface-only cells, and fail closed when a
    # mapped source names a cell no such liberty defines (hierarchy -check also rejects it).
    if mapped_cells(_kit_sources(kit)):
        for _p in platform_libs():
            line = f'read_liberty -lib -ignore_miss_func {_p}'
            if line not in libs:
                libs.append(line)
    defines = ['-DSYNTHESIS'] + [v if v.startswith('-D') else '-D'+v for v in cfg.get('VERILOG_DEFINES', [])]
    includes = ['-I'+v for v in cfg.get('VERILOG_INCLUDE_DIRS', []) + cfg.get('SYNTH_INCLUDE_DIRS', [])]
    hierarchy = f'hierarchy -check -top {top[0]}'
    capture = []
    if checkpoint is not None:
        capture = [
            hierarchy + ' -keep_positionals -keep_portwidths -nodefaults',
            'select *', f'write_rtlil -selected {checkpoint}/active.rtlil',
            'select =A:blackbox =A:whitebox', f'write_rtlil -selected {checkpoint}/lint_boxes.rtlil',
            'select -clear',
        ]
    return '\n'.join(libs + ['verilog_defines ' + ' '.join(dict.fromkeys(defines))] +
                     # -defer as ORFS synth: modules elaborate once, with the parameters they are instantiated
                     # with (FLOW-CANARY 10-25: without it 'initial if(P<1) $fatal' guards fired on the default
                     # parameters -- qkd_static_k_issuer RESPONSE_LAT=0 -- and failed every KV head kit's lint);
                     # -noautowire still rejects implicit nets under -defer (checked on the orfs:asap7lock yosys).
                     # Native headers preserve content-only ROM parameters omitted by Liberty.
                     [('read_verilog -lib -overwrite -sv -noautowire '
                       if re.search(r'_bb\.(?:v|sv)$', s) else
                       'read_verilog -defer -sv -noautowire ') +
                      ' '.join(includes + [s]) for s in sources] +
                     # Optional actual-top liveness for macro-composed parents: hierarchy-local dead outputs can
                     # retain undriven cones whose consumers disappear only across module boundaries. Flatten
                     # before pruning preserves every LIVE undriven top connection for check -assert.
                     parameter_commands + capture + [hierarchy, 'proc'] +
                     dead_output_commands +
                     (['flatten', 'opt_expr -keepdc'] if (cfg.get('OT_RTL_LINT_FLATTEN') == ['1'] if flatten is None else flatten) else []) + [
                                           # Check the elaborated live design. Dead parameter-disabled cones can
                                           # retain unassigned legacy wires after proc (safe4 PIPE=2); live
                                           # undriven nets still survive opt_clean and fail check -assert.
                                           'opt_clean'] +
                     ([f'write_json {mount}/kit_assembly_elaborated.json']
                      if (kit / 'kit_assembly.json').is_file() or cfg.get('OT_NATIVE_SRAM_PATHS') == ['1'] else []) +
                     ([f'write_json {mount}/rtl_lint_elaborated.json'] if cfg.get('OT_PRIVATE_HHP_CLOCK_MESH') == ['1'] else []) + ['check -assert']) + '\n'


# ---- YOSYS-CONCAT 10-26: reject source forms that the flow's yosys read_verilog -sv (0.68+post, orfs:asap7lock)
# mis-elaborates SILENTLY (characterised against read_slang in the same binary, 520 probes, 0 silent misses):
#  YC1  a concatenation / replication member that is an operator expression (binary op, ?:) containing a
#       non-constant size or type cast N'(e) with |e| > N is sized at the UNCAST width: every more significant
#       member shifts up by |e|-N bits (usually off the top).  {3'b010,5'd0,({1'(s/2),..}^3'(..))} -> {8'h00,..}
#       (QC-LEC-4 N59 bout_x3.q[521]).  A bare cast member {K,2'(x)}, a bare nested concat {K,{1'(a),1'(b)}} and a
#       cast of a constant (literal / parameter / genvar expression) elaborate correctly.
#  YC2  a unary prefix operator directly before a size cast: |2'(x) parses as (|2)'(x) = 1'(x); ^ likewise
#       (silent); ~ - & ! give a negative / zero size (loud).  Parenthesise: |(2'(x)).
# Both are rejected without width inference (a widening cast in YC1 position is rejected too): fix = give the cast
# its own named sized wire (or parenthesise it for YC2), then concatenate.
_YC_KEEP_SIGN = {'signed', 'unsigned', 'const', 'type'}
_YC_KEYWORDS = {'assign', 'return', 'else', 'begin', 'if', 'case', 'default', 'or', 'and', 'not'}
_YC_CAST = re.compile(r"(\d+|[A-Za-z_][A-Za-z0-9_$]*|\)|\])\s*'\s*\(")
_YC_SIZED = re.compile(r"\d*\s*'\s*[sS]?[bBoOdDhH]\s*[0-9a-fA-FxXzZ_?]+|'[01xXzZ]\b|\b\d+(?:\.\d+)?\b")
_YC_NOISE = re.compile(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\\n])*"', re.S)


def _yc_strip(text):
    """comments and strings -> blanks, newlines kept (offsets and line numbers survive)"""
    return _YC_NOISE.sub(lambda m: re.sub(r'[^\n]', ' ', m.group(0)), text)


def _yc_match(t):
    """{open index: close index} of balanced ( [ { brackets"""
    pairs, stack, match = {')': '(', ']': '[', '}': '{'}, [], {}
    for m in re.finditer(r'[()\[\]{}]', t):
        c, i = m.group(0), m.start()
        if c in '([{':
            stack.append((c, i))
        elif stack and stack[-1][0] == pairs[c]:
            match[stack.pop()[1]] = i
        else:
            stack = []          # unbalanced: forget the open groups
    return match


def _yc_casts(t, match):
    """sorted [(cast start, '(' index, ')' index)] of size / type casts"""
    out = []
    for m in _YC_CAST.finditer(t):
        if m.group(1) in _YC_KEEP_SIGN:
            continue
        p = m.end() - 1
        if p not in match:
            continue
        start = m.start(1)
        if m.group(1) in ')]':       # (W+1)'(x) / logic [3:0]'(x): the size is the bracket group before
            opener = next((o for o in (start - 1 - k for k in range(0, 4096)) if o >= 0 and match.get(o) == start), None)
            start = start if opener is None else opener
        out.append((start, p, match[p]))
    return out


def _yc_constant(t, p, q, consts):
    names = re.findall(r'[A-Za-z_$][A-Za-z0-9_$]*', _YC_SIZED.sub(' ', t[p + 1:q]))
    return all(n in consts or n in ('$clog2', '$bits') for n in names)


def _yc_bare(t, match, a, b):
    """member t[a:b] without surrounding whitespace / parentheses"""
    while True:
        while a < b and t[a].isspace():
            a += 1
        while b > a and t[b - 1].isspace():
            b -= 1
        if a < b and t[a] == '(' and match.get(a) == b - 1:
            a, b = a + 1, b - 1
            continue
        return a, b


def _yc_split(t, match, a, b):
    """top-level comma split of t[a:b] -> [(start, end)]"""
    parts, s, j = [], a, a
    while j < b:
        if t[j] in '([{' and j in match:
            j = match[j] + 1
            continue
        if t[j] == ',':
            parts.append((s, j)); s = j + 1
        j += 1
    parts.append((s, b))
    return parts


_YC_REL = re.compile(r'&&|\|\||===|!==|==|!=|<=|>=|(?<![<>])[<>](?![<>=])')


def _yc_top(t, match, a, b):
    """t[a:b] with every bracket group blanked (top level only)"""
    out, j = [], a
    while j < b:
        if t[j] in '([{' and j in match and match[j] < b:
            out.append(t[j] + ' ' * (match[j] - j - 1) + t[match[j]]); j = match[j] + 1
        else:
            out.append(t[j]); j += 1
    return ''.join(out)


def _yc_risky(t, match, casts, starts, consts, a, b, bare_ok=True):
    """True when member t[a:b] may be mis-sized by YC1: an operator expression holding a variable cast whose width
    reaches the member width.  Exempt (proven correct by probe): a bare cast, a bare nested concat, a cast of a
    constant, a cast inside an index [..] or a call argument f(..), the condition of ?:, and any member whose top
    level is a relational / equality / logical operator (1-bit self-determined result)."""
    import bisect
    a, b = _yc_bare(t, match, a, b)
    if a >= b or (bare_ok and t[a] == '{' and match.get(a) == b - 1):
        return False
    top = _yc_top(t, match, a, b)
    q = top.find('?')
    if q >= 0:                                  # cond ? x : y -> only the branches size the member
        depth, k = 0, q + 1
        while k < len(top):
            if top[k] == '?':
                depth += 1
            elif top[k] == ':':
                if depth == 0:
                    break
                depth -= 1
            k += 1
        return (_yc_risky(t, match, casts, starts, consts, a + q + 1, a + k, False) or     # a ?: branch is
                _yc_risky(t, match, casts, starts, consts, a + k + 1, b, False))           # context-sized
    if _YC_REL.search(top):
        return False
    masked = []
    for j in range(a, b):                       # index groups and call arguments
        if t[j] in '[(' and j in match:
            if t[j] == '[' or re.search(r"[A-Za-z_$][\w$]*\s*$", t[max(a, j - 64):j]) and \
                    not re.search(r"\b(?:signed|unsigned)\s*$", t[max(a, j - 16):j]):
                masked.append((j, match[j]))
    inner = [c for c in casts[bisect.bisect_left(starts, a):bisect.bisect_left(starts, b)]
             if not _yc_constant(t, c[1], c[2], consts) and not any(x < c[0] and c[2] <= y for x, y in masked)]
    if not inner or bare_ok and any(c[0] == a and c[2] == b - 1 for c in casts[bisect.bisect_left(starts, a):
                                                                              bisect.bisect_left(starts, a + 1)]):
        return False                            # no variable cast / the member is one bare cast (self-sized)
    if not bare_ok:
        return True
    r = re.match(r'[^{]*\{', t[a:b])            # replication count{inner}: inner scanned on its own
    if r and match.get(a + r.end() - 1) == b - 1 and not any(c[0] < a + r.end() - 1 for c in inner):
        return False
    return True


def yosys_cast_hits(text):
    """sorted [(line, rule, snippet)] of YC1 / YC2 forms in SystemVerilog source text"""
    if not re.search(r"'\s*\(", text):
        return []
    import bisect
    t = _yc_strip(text)
    match = _yc_match(t)
    casts = _yc_casts(t, match)
    if not casts:
        return []
    starts = [c[0] for c in casts]
    consts = set()
    for decl in re.finditer(r'\b(?:parameter|localparam)\b([^;]*)', t):     # parameter [W:0] A=1, B=2
        consts.update(re.findall(r'([A-Za-z_]\w*)\s*(?:\[[^\]]*\]\s*)*=(?!=)', decl.group(1)))
    consts.update(re.findall(r'\bgenvar\s+([A-Za-z_]\w*)', t))
    nl = [m.start() for m in re.finditer('\n', t)]
    line = lambda i: bisect.bisect_left(nl, i) + 1
    snip = lambda a, b: ' '.join(text[a:b].split())[:160]
    hits = set()
    for (s, p, q) in casts:                                  # YC2: unary prefix operator before a cast
        k = s - 1
        while k >= 0 and (t[k].isspace() or t[k] in '|&^~-!'):
            k -= 1
        toks = re.findall(r'\|\||&&|~\^|\^~|~&|~\||[|&^~!-]', t[k + 1:s])
        if not toks:
            continue
        w = re.search(r'([A-Za-z_][A-Za-z0-9_$]*)\s*$', t[max(0, k - 40):k + 1])
        operand = k >= 0 and (t[k].isalnum() or t[k] in "_)]}$'") and not (w and w.group(1) in _YC_KEYWORDS)
        if operand and toks[0] in ('||', '&&', '~^', '^~', '|', '&', '^', '-'):
            toks = toks[1:]                                  # binary: a | 2'(x), a - 2'(x) parse correctly
        if toks:
            hits.add((line(s), 'YC2', snip(k + 1, q + 1)))
    for i, j in match.items():                               # YC1: concat / replication members
        if t[i] != '{':
            continue
        k = i - 1
        while k >= 0 and t[k].isspace():
            k -= 1
        if k >= 0 and t[k] == "'":
            continue                                         # assignment pattern '{..}
        lo, hi = bisect.bisect_left(starts, i), bisect.bisect_left(starts, j)
        if lo == hi or ';' in t[i + 1:j]:
            continue                                         # no cast inside / block-like braces (struct body)
        for a, b in _yc_split(t, match, i + 1, j):
            a, b = _yc_bare(t, match, a, b)
            if a >= b or (t[a] == '{' and match.get(a) == b - 1):
                continue                                     # empty / bare nested concat (scanned on its own)
            if not _yc_risky(t, match, casts, starts, consts, a, b):
                continue
            hits.add((line(a), 'YC1', snip(a, b)))
    return sorted(hits)


def yosys_cast_scan(paths):
    """{path: [(line, rule, snippet)]} over the existing SystemVerilog / Verilog sources"""
    out = {}
    for s in paths:
        p = Path(s)
        if p.suffix in ('.sv', '.v', '.svh', '.vh') and p.is_file():
            h = yosys_cast_hits(p.read_text(errors='replace'))
            if h:
                out[str(p)] = h
    return out


def _kit_sources(kit):
    """VERILOG_FILES as readable paths (container /work/... resolved against the kit when run outside it)"""
    out = []
    for s in config(kit).get('VERILOG_FILES', []):
        p = Path(s)
        if not p.is_file() and s.startswith('/work/'):
            p = kit / s[len('/work/'):]
        out.append(p)
    return out


def rtl_hash(kit):
    """GEN-LINT-JOIN 12-24: identity of the RTL a lint judged = sha256 over config.mk (defines, params, VERILOG_FILES list) and the bytes of every VERILOG_FILES source.
    Computed the same on the host and inside the container (names are the container paths of the config).  Includes of the sources are not walked."""
    kit = Path(kit)
    files = {}
    for s in config(kit).get('VERILOG_FILES', []):
        p = Path(s)
        if not p.is_file() and s.startswith('/work/'):
            p = kit / s[len('/work/'):]
        files[s] = _sha_file(p)
    return hashlib.sha256(json.dumps(dict(config=_sha_file(kit / 'config.mk'), files=dict(sorted(files.items()))), sort_keys=True).encode()).hexdigest()


GEN_LINT_DEAD_S = 600            # a running gen_lint whose heartbeat is older than this is dead (it beats every 30 s)
GEN_LINT_QUEUE_MAX_S = 4 * 3600  # a gen_lint still queued (no memory admission) after this long is given up


def gen_lint_state(kit, expect=None, now=None):
    """GEN-LINT-JOIN 12-24: the verdict run_kit's join reads.  -> (code, text): 0 PASS for exactly this RTL hash, 2 PENDING (the detached lint is alive), 1 FAIL
    (verdict FAIL, no verdict and no pending marker, a verdict for other RTL or without a hash, a dead / over-queued lint, unreadable)."""
    kit = Path(kit)
    now = time.time() if now is None else now
    try:
        h = expect or rtl_hash(kit)
    except Exception as error:                      # noqa: BLE001 -- an RTL hash that cannot be computed is no PASS
        return 1, f'RTL hash not computable: {error}'
    try:
        gl = kit / 'gen_lint.json'
        if gl.is_file():
            rec = json.loads(gl.read_text())
            if rec.get('verdict') != 'PASS':
                return 1, f"gen_lint verdict {rec.get('verdict')}"
            if not rec.get('rtl_hash'):
                return 1, 'gen_lint.json carries no rtl_hash: not a verdict for this kit RTL'
            if rec['rtl_hash'] != h:
                return 1, f"gen_lint.json judged other RTL ({rec['rtl_hash'][:12]} != {h[:12]})"
            return 0, 'PASS ' + h[:12]
        pf = kit / 'LINT_PENDING'
        if not pf.is_file():
            return 1, 'no gen_lint.json and no LINT_PENDING'
        p = json.loads(pf.read_text())
        if p.get('rtl_hash') != h:
            return 1, 'LINT_PENDING names other RTL'
        age = now - float(p.get('beat') or 0)
        if p.get('state') == 'running':
            return (1, f'gen_lint died: no heartbeat for {age:.0f} s') if age > GEN_LINT_DEAD_S else (2, 'PENDING running')
        age = now - float(p.get('marked') or 0)
        return (1, f'gen_lint never started: queued {age:.0f} s') if age > GEN_LINT_QUEUE_MAX_S else (2, 'PENDING queued')
    except (OSError, ValueError, TypeError, AttributeError) as error:
        return 1, f'gen_lint state unreadable: {error}'


PLATFORM_LIB_GLOB = '/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_*_RVT_TT_nldm_*.lib*'
# KIT-WAVE-8 10-31: an attribute prefix '(* keep *) HB4xp67_ASAP7_75t_R u_hb (...)' (ot_hgi_seq ot_hdly) is an RTL
# platform-cell instance too; without it the HB4 (SIMPLE lib) was never read and HBM d44o hnx_rp3lp3h_n failed GEN_LINT.
_CELL_INST = re.compile(r'^[ \t]*(?:\(\*.*?\*\)[ \t]*)*([A-Za-z_][A-Za-z0-9_]*_ASAP7_75t_[A-Za-z0-9_]+)[ \t]+[\\A-Za-z_]', re.M)


def platform_libs(pattern=None):
    import glob as _glob
    return sorted(_glob.glob(pattern or PLATFORM_LIB_GLOB))


def mapped_cells(paths):
    """{cell type: count} of ASAP7 platform cells instantiated in the readable sources (empty -> RTL only)"""
    out = {}
    for p in paths:
        p = Path(p)
        if p.suffix in ('.v', '.sv') and p.is_file():
            for c in _CELL_INST.findall(p.read_text(errors='replace')):
                out[c] = out.get(c, 0) + 1
    return out


def liberty_cells(paths):
    import gzip
    cells = set()
    for p in paths:
        p = str(p)
        text = (gzip.open(p, 'rt', errors='replace') if p.endswith('.gz') else open(p, errors='replace')).read()
        cells.update(re.findall(r'\bcell\s*\(\s*"?([A-Za-z_][A-Za-z0-9_]*)"?\s*\)', text))
    return cells


def mapped_cell_errors(kit, pattern=None):
    """fail-closed check: every platform cell a mapped source instantiates is defined by an RVT TT liberty"""
    used = mapped_cells(_kit_sources(kit))
    if not used:
        return []
    libs = platform_libs(pattern)
    if not libs:
        return [f'ERROR: mapped-netlist source but no ASAP7 RVT TT liberty matches {pattern or PLATFORM_LIB_GLOB}']
    known = liberty_cells(libs)
    return [f'ERROR: mapped-netlist cell {c} ({n} instances) is not defined by any ASAP7 RVT TT liberty'
            for c, n in sorted(used.items()) if c not in known]


CHECK_PROB_RE = re.compile(r'Warning: .*(?:no driver|conflicting drivers|logic loop|conflict(?:s|ing)? with|undriven)')
UNDRIVEN_RE = re.compile(r'^\s*Warning: Wire .* is used but has no driver\.\s*$')


def undriven_lines(log):
    return [ln for ln in log.splitlines() if UNDRIVEN_RE.match(ln)]


def dead_undriven_only(log):
    """True when the hierarchical `check -assert` failed and every check problem it reported is an undriven wire (no
    conflicting drivers, logic loops, hierarchy or frontend errors): only then is the flattened live-design re-check
    meaningful."""
    probs = [ln for ln in log.splitlines() if CHECK_PROB_RE.search(ln)]
    und = undriven_lines(log)
    errs = [ln for ln in log.splitlines() if re.search(r'\bERROR:', ln)]
    return bool(und) and len(und) == len(probs) and bool(errs) and all(re.search(r'Found (?:and reported )?\d+ problems', e) for e in errs)


# ---- LINT-CACHE 12-23 (COORD): the yosys lint is one thread and takes 45-65 min on an S81 slice; every arm with the same
# RTL repeats it.  A PASS of the yosys step is reused when the key is identical.  OFF unless OT_RTL_LINT_CACHE names a
# directory (host scratch2; the kit runner mounts it at /lintcache and passes the container path).  Only the yosys
# run is cached (rc 0, its log, the write_json files it writes into the kit); every check after it (kit assembly, native
# SRAM paths, cast scan, mapped cells) runs again on every kit.  A FAIL is never stored.  Any input that is missing,
# unreadable or not understood makes the key unavailable -> a fresh yosys run.  Entries are copied, never hard linked.
CACHE_ENV = 'OT_RTL_LINT_CACHE'
CACHE_SCHEMA = 'opentallas.rtl_lint_cache.v1'
# yosys commands the key accounts for; any other command in the script (a write_rtlil checkpoint, source, tcl, plugin)
# touches files or state the key does not cover: not cacheable
_CACHEABLE_CMDS = {'read_liberty', 'read_verilog', 'verilog_defines', 'chparam', 'hierarchy', 'proc', 'opt_hier', 'flatten',
                   'opt_expr', 'opt_clean', 'write_json', 'check'}
_INC_RE = re.compile(r'^[ \t]*`include[ \t]+"([^"\n]+)"', re.M)
_MEM_RE = re.compile(r'\$readmem[hb][ \t]*\([ \t]*"([^"\n]+)"')


class Uncacheable(Exception):
    pass


_COMMENT_RE = re.compile(r'"(?:\\.|[^"\\\n])*"|//[^\n]*|/\*.*?\*/', re.S)
_INC_ANY_RE = re.compile(r'`include\b')
_MEM_ANY_RE = re.compile(r'\$readmem[a-z]*\b')


def _no_comments(text):
    """comments -> blanks (newlines kept); string literals are left alone"""
    return _COMMENT_RE.sub(lambda m: m.group(0) if m.group(0)[0] == '"' else re.sub(r'[^\n]', ' ', m.group(0)), text)


def _sha_file(path):
    h = hashlib.sha256()
    try:
        with open(path, 'rb') as f:
            for block in iter(lambda: f.read(1 << 20), b''):
                h.update(block)
    except OSError as error:
        raise Uncacheable(f'unreadable input {path}: {error}')
    return h.hexdigest()


def _kit_path(kit, name, mount='/work'):
    """container path -> host path (the kit is mounted at /work)"""
    name = str(name)
    if name == mount or name.startswith(mount + '/'):
        return kit / name[len(mount) + 1:]
    return Path(name)


def cache_key(kit, ys_text, yosys, mount='/work', exe_sha256=None):
    """-> (key hex, key document).  Raises Uncacheable when any input cannot be read or the script is not fully understood."""
    files, writes, incdirs = {}, [], []
    queue = []                           # (name, scan): scan = read it for `include / $readmem references
    for line in ys_text.splitlines():
        tok = line.split()
        if not tok:
            continue
        if tok[0] not in _CACHEABLE_CMDS:
            raise Uncacheable(f'yosys command {tok[0]} is not covered by the key')
        if tok[0] == 'read_liberty':
            queue.append((tok[-1], False))
        elif tok[0] == 'read_verilog':
            rest = tok[1:]
            incdirs += [t[2:] for t in rest if t.startswith('-I') and len(t) > 2]
            queue += [(t, True) for t in rest if not t.startswith('-')]
        elif tok[0] == 'write_json':
            if len(tok) != 2 or not tok[1].startswith(mount + '/') or '/' in tok[1][len(mount) + 1:]:
                raise Uncacheable('write_json outside the kit root')
            writes.append(tok[1][len(mount) + 1:])
    cwd = os.getcwd()
    seen = set()
    while queue:
        name, scan = queue.pop()
        if (name, scan) in seen:
            continue
        seen.add((name, scan))
        path = _kit_path(kit, name, mount)
        files[name] = _sha_file(path)
        if scan:
            try:
                text = path.read_text(errors='replace')
            except OSError as error:
                raise Uncacheable(f'unreadable source {name}: {error}')
            text = _no_comments(text)
            incs, mems = _INC_RE.findall(text), _MEM_RE.findall(text)
            # every `include / $readmem occurrence must be one of the literal forms keyed here; a parameter or macro file
            # name, a split line, `include after other text on its line ... is not modelled: run the lint normally
            if len(_INC_ANY_RE.findall(text)) != len(incs) or len(_MEM_ANY_RE.findall(text)) != len(mems):
                raise Uncacheable(f'{name}: an include/readmem form the key does not model')
            for ref, nested in [(r, True) for r in incs] + [(r, False) for r in mems]:
                # (a bare relative name is resolved against the process working directory, which is yosys's too)
                # yosys resolves a relative name against its working directory, the -I directories and the including
                # file's directory; which one it takes is not modelled here, so EVERY existing candidate is keyed
                # (a same-named file in two places with different content can then never be keyed by the wrong one)
                cands = [str(Path(name).parent / ref)] + [str(Path(d) / ref) for d in incdirs] + [ref, f'{mount}/{ref}']
                hits = []
                for c in cands:
                    if c not in hits and _kit_path(kit, c, mount).is_file():
                        hits.append(c)
                if not hits:
                    raise Uncacheable(f'{name}: include/readmem {ref} not found')
                queue += [(h, nested) for h in hits]
    if exe_sha256:                       # yosys runs in a container (gen_lint): the caller names the image id
        exe_sha = exe_sha256
    else:
        exe = shutil.which(yosys)
        if not exe:
            raise Uncacheable(f'yosys binary {yosys} not found')
        exe_sha = _sha_file(os.path.realpath(exe))
    doc = dict(schema=CACHE_SCHEMA, script_sha256=hashlib.sha256(ys_text.encode()).hexdigest(),
               lint_py_sha256=_sha_file(Path(__file__).resolve()), yosys_sha256=exe_sha,
               yosys_argv=['-q', '-s', '<script>'], cwd=cwd, files=dict(sorted(files.items())), writes=sorted(writes))
    return hashlib.sha256(json.dumps(doc, sort_keys=True).encode()).hexdigest(), doc


def _cache_dir():
    v = os.environ.get(CACHE_ENV)
    return Path(v) if v else None


def _cache_lookup(root, key, doc, schema=CACHE_SCHEMA):
    """-> (entry dir, entry.json sha, log text) of a valid entry, else None.  Anything unreadable, truncated or different is a miss."""
    entry = root / key[:2] / key
    try:
        meta = json.loads((entry / 'entry.json').read_text())
        if meta.get('schema') != schema or meta.get('key') != key or meta.get('key_doc') != doc or meta.get('rc') != 0:
            return None
        log = (entry / 'log.txt').read_bytes()
        if hashlib.sha256(log).hexdigest() != meta.get('log_sha256') or len(log) != meta.get('log_bytes'):
            return None
        out = meta.get('outputs', {})
        if sorted(out) != sorted(doc['writes']):
            return None
        for name, (sha, size) in out.items():
            f = entry / 'out' / name
            if not f.is_file() or f.stat().st_size != size or _sha_file(f) != sha:
                return None
        return entry, _sha_file(entry / 'entry.json'), log.decode(errors='replace')
    except (OSError, ValueError, TypeError, AttributeError):
        return None


def _cache_store(root, key, doc, kit, log, mount='/work', schema=CACHE_SCHEMA):
    """store a PASS; -> entry dir or None (never raises: the cache must not fail a lint)."""
    try:
        entry = root / key[:2] / key
        tmp = root / key[:2] / f'.tmp-{key}-{os.getpid()}-{time.time_ns()}'
        (tmp / 'out').mkdir(parents=True)
        outputs = {}
        for name in doc['writes']:
            src = kit / name
            if not src.is_file():
                shutil.rmtree(tmp, ignore_errors=True)
                return None
            shutil.copyfile(src, tmp / 'out' / name)
            outputs[name] = [_sha_file(tmp / 'out' / name), (tmp / 'out' / name).stat().st_size]
        raw = log.encode()
        (tmp / 'log.txt').write_bytes(raw)
        (tmp / 'entry.json').write_text(json.dumps(dict(
            schema=schema, key=key, key_doc=doc, rc=0, log_sha256=hashlib.sha256(raw).hexdigest(), log_bytes=len(raw),
            outputs=outputs, created=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), source_kit=str(kit)), indent=1) + '\n')
        if entry.exists():      # an invalid entry is set aside, never deleted
            entry.rename(entry.with_name(f'{key}.invalid-{time.time_ns()}'))
        tmp.rename(entry)
        return entry
    except OSError:
        return None


def yosys_step(kit, ys, yosys, receipt):
    """run (or reuse) one yosys lint script.  -> (returncode, log).  receipt['lint_cache'] says what happened when the cache is on."""
    root = _cache_dir()
    key = doc = None
    if root is not None:
        try:
            key, doc = cache_key(kit, ys.read_text(), yosys)
        except (Uncacheable, OSError) as error:
            receipt['lint_cache'] = dict(status='RUN', reason=f'no key: {error}')
        else:
            hit = _cache_lookup(root, key, doc)
            if hit is not None:
                entry, entry_sha, log = hit
                for name in doc['writes']:
                    shutil.copyfile(entry / 'out' / name, kit / name)
                host = os.environ.get('OT_RTL_LINT_CACHE_HOST') or str(root)
                print(f"LINT-REUSED {key[:12]} {Path(host) / key[:2] / key}", flush=True)   # GATE-REUSE 12-24: one line, key + record path
                receipt['lint_cache'] = dict(status='REUSED', key=key, reused_from=str(Path(host) / key[:2] / key),
                                             entry_sha256=entry_sha, source_kit=json.loads((entry / 'entry.json').read_text()).get('source_kit'))
                return 0, log
    result = subprocess.run([yosys, '-q', '-s', str(ys)], text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    try:                              # LINT-JOIN 12-24 (PR-REVIEW-4 on #1075): the lint's memory is added to the flow's inside one container cap -> say what it was
        import resource
        peak = round(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024)
        receipt['yosys_peak_rss_mb'] = peak
        print(f'RTL_LINT yosys peak RSS {peak} MB (add this to the unit --mem when OT_LINT_JOIN=grt runs it beside the flow)', flush=True)
    except (ImportError, OSError):
        pass
    if root is not None and key is not None:
        stored = _cache_store(root, key, doc, kit, result.stdout) if result.returncode == 0 else None
        receipt['lint_cache'] = dict(status='STORED' if stored else 'RUN', key=key,
                                     **({} if stored or result.returncode else {'reason': 'store failed'}),
                                     **({'reason': 'FAIL is never cached'} if result.returncode else {}))
    return result.returncode, result.stdout


class _Result:
    def __init__(self, returncode, stdout):
        self.returncode, self.stdout = returncode, stdout


# ---- NBA-ORDER 12-28 (KV-SIGN, mu.sv abort_q): yosys 0.68+post read_verilog puts a nonblocking assignment that sits directly in an if / case
# branch BEFORE an earlier nested conditional of that branch, so the earlier one wins:  if(en) begin if(w) q<=0; q<=pa; end  gives w ? 0 : pa (IEEE and
# read_slang: pa).  The same two statements directly in the always body are read correctly.  NB1 finds the form in yosys's own parse tree
# (-dump_ast1); it applies only when synthesis uses read_verilog.  Not looked into: assignments made inside a task.
_AST_LINE = re.compile(r'^( +)(AST_\w+) <([^>]*?):(\d+)\.\d+-\d+\.\d+> \[0x[0-9a-f]+\](.*)$')


def _ast_tree(dump):
    """the -dump_ast1 text -> root node [type, file, line, rest, children]"""
    root = ['ROOT', '', 0, '', []]
    stack = [(-1, root)]
    for text in dump.splitlines():
        m = _AST_LINE.match(text)
        if not m:
            continue
        depth = len(m.group(1))
        node = [m.group(2), m.group(3), int(m.group(4)), m.group(5), []]
        while stack[-1][0] >= depth:
            stack.pop()
        stack[-1][1][4].append(node)
        stack.append((depth, node))
    return root


def _ast_name(node):
    m = re.search(r"str='\\?([^']*)'", node[3])
    return m.group(1) if m else None


_AST_OPS = {'AST_ADD': lambda a, b: a + b, 'AST_SUB': lambda a, b: a - b, 'AST_MUL': lambda a, b: a * b,
            'AST_DIV': lambda a, b: a // b if b else None, 'AST_MOD': lambda a, b: a % b if b else None,
            'AST_SHIFT_LEFT': lambda a, b: a << b if 0 <= b < 32 else None, 'AST_SHIFT_RIGHT': lambda a, b: a >> b if 0 <= b < 32 else None,
            'AST_LT': lambda a, b: int(a < b), 'AST_LE': lambda a, b: int(a <= b), 'AST_GT': lambda a, b: int(a > b),
            'AST_GE': lambda a, b: int(a >= b), 'AST_NE': lambda a, b: int(a != b)}


def _ast_value(node, env):
    """integer value of an expression of literals, parameters (at their declared defaults) and loop variables, else None"""
    kind, kids = node[0], node[4]
    if kind == 'AST_CONSTANT':
        m = re.search(r"bits='([01]+)'", node[3])
        if not m:
            return None
        v = int(m.group(1), 2)
        return v - (1 << len(m.group(1))) if ' signed' in node[3] and len(m.group(1)) > 1 and m.group(1)[0] == '1' else v
    if kind == 'AST_IDENTIFIER':
        return env.get(_ast_name(node)) if not kids else None
    if kind in ('AST_SELFSZ', 'AST_TO_SIGNED', 'AST_TO_UNSIGNED') and len(kids) == 1:
        return _ast_value(kids[0], env)
    if kind == 'AST_FCALL' and _ast_name(node) == '$clog2' and len(kids) == 1:
        v = _ast_value(kids[0], env)
        return None if v is None or v < 0 else max(v - 1, 0).bit_length()
    if kind == 'AST_NEG' and len(kids) == 1:
        v = _ast_value(kids[0], env)
        return None if v is None else -v
    if kind in _AST_OPS and len(kids) == 2:
        a, b = _ast_value(kids[0], env), _ast_value(kids[1], env)
        return None if a is None or b is None else _AST_OPS[kind](a, b)
    return None


def _ast_lhs(assign, env, iteration, signals=frozenset()):
    """[(name, dimensions)] written by an AST_ASSIGN_LE; a dimension is the set of indexes it covers, or for an index that cannot be
    evaluated its (expression, loop iteration)"""
    target = next((c for c in assign[4] if c[0] in ('AST_IDENTIFIER', 'AST_CONCAT')), None)
    out, todo = [], [target] if target else []
    while todo:
        n = todo.pop()
        if n[0] == 'AST_CONCAT':
            todo.extend(n[4])
            continue
        name = _ast_name(n)
        if name is None:
            continue
        ranges = []
        for c in n[4]:
            if c[0] == 'AST_RANGE':
                ranges.append(c)
            elif c[0] == 'AST_MULTIRANGE':
                ranges += c[4]
        dims = []
        for r in ranges:
            v = [_ast_value(x, env) for x in r[4]]
            if v and None not in v and max(v) - min(v) < 65536:
                dims.append(frozenset(range(min(v), max(v) + 1)))
            else:
                dims.append((';'.join(x[0] + ''.join(re.findall(r"(?:str|bits)='[^']*'", x[3])) for x in _ast_nodes(r)), iteration,
                             any(x[0] == 'AST_IDENTIFIER' and _ast_name(x) in signals for x in _ast_nodes(r))))
        out.append((name, tuple(dims)))
    return out


def _ast_nodes(node):
    todo = [node]
    while todo:
        n = todo.pop()
        yield n
        todo.extend(n[4])


def _ast_overlap(a, b):
    """may the writes a and b hit a common bit?  A dimension one of them does not index covers all of it.  Two unevaluated indexes of the
    same expression in different loop iterations are taken to be different words; anything else unevaluated overlaps."""
    if a[0] != b[0]:
        return a[0].startswith(b[0] + '.') or b[0].startswith(a[0] + '.')
    for x, y in zip(a[1], b[1]):
        if isinstance(x, frozenset) and isinstance(y, frozenset):
            if not x & y:
                return False
        elif isinstance(x, tuple) and isinstance(y, tuple) and x[0] == y[0] and x[1] != y[1]:
            return False
    return True


class _Earlier:
    """the conditional writes of a branch, indexed by signal so that a large branch stays linear"""

    def __init__(self):
        self.by = {}                                     # signal (to the first '.') -> [{name: indexes covered by one-dimension writes}, {other writes}]

    def add(self, writes):
        for name, dims in writes:
            one, other = self.by.setdefault(name.split('.')[0], [{}, {}])
            if len(dims) == 1 and isinstance(dims[0], frozenset):
                one.setdefault(name, set()).update(dims[0])
            else:
                other[(name, dims)] = None

    def hit(self, target):
        entry = self.by.get(target[0].split('.')[0])
        if entry is None:
            return False
        name, dims = target
        covered = entry[0].get(name)
        if covered is not None:
            if not dims or not isinstance(dims[0], frozenset) or not covered.isdisjoint(dims[0]):
                return True
        if any(_ast_overlap(target, (n, (frozenset(v),))) for n, v in entry[0].items() if n != name):
            return True
        return any(_ast_overlap(target, w) for w in entry[1])


def _ast_iterations(loop, env):
    """(loop variable, [its value in each iteration]).  At most 256; 64 where only the bound is unknown; two iterations of unknown value
    (None) where the start or the step is."""
    kids = loop[4]
    if loop[0] != 'AST_FOR' or len(kids) != 4:
        return None, [None, None]
    var = _ast_name(kids[0][4][0]) if kids[0][4] else None
    value = _ast_value(kids[0][4][1], env) if len(kids[0][4]) == 2 else None
    values = []
    while var is not None and value is not None and len(values) < 256:
        inner = {**env, var: value}
        cond = _ast_value(kids[1], inner)
        if cond is None and len(values) >= 64:           # bound unknown: enough iterations to meet the literal indexes beside the loop
            return var, values
        if cond == 0:
            return var, values
        values.append(value)
        value = _ast_value(kids[2][4][1], inner) if len(kids[2][4]) == 2 else None
    return var, values if len(values) == 256 else [None, None]


def nba_order_hits(dump):
    """sorted [(file, line, signal)]: a direct nonblocking assignment in a branch after a nested conditional of the branch wrote the same bits.
    Loops are unrolled (at most 256 times each, 4096 for a nest); parameters stand at their declared defaults."""
    hits, assigns = set(), {}
    tree = _ast_tree(dump)
    loop_names = {_ast_name(n[4][0][4][0]) for n in _ast_nodes(tree) if n[0] == 'AST_FOR' and n[4] and n[4][0][4]}
    signals = frozenset(_ast_name(n) for n in _ast_nodes(tree) if n[0] in ('AST_WIRE', 'AST_AUTOWIRE')) - loop_names

    def has_le(node):                                    # a loop without a nonblocking assignment (combinational arithmetic) is not unrolled
        if id(node) not in assigns:
            assigns[id(node)] = node[0] == 'AST_ASSIGN_LE' or any([has_le(c) for c in node[4]])
        return assigns[id(node)]

    def walk(node, env, iteration, earlier, size=1):
        """earlier: the conditional writes before this point in the current branch, None outside a branch"""
        kind = node[0]
        if kind in ('AST_FOR', 'AST_WHILE', 'AST_REPEAT'):
            if not has_le(node):
                return []
            var, values = _ast_iterations(node, env)
            values = values[:max(2, 4096 // size)]
            wrote = []
            for n, value in enumerate(values):
                inner = {k: v for k, v in env.items() if k != var}
                if value is not None:
                    inner[var] = value
                for body in node[4]:
                    if body[0] == 'AST_BLOCK':
                        got = walk(body, inner, (*iteration, (id(node), n)), earlier, size * len(values))
                        wrote += got
            return wrote
        if kind == 'AST_ASSIGN_LE':
            writes = _ast_lhs(node, env, iteration, signals)
            for target in writes:
                # yosys keeps the order where the direct write's index reads a signal, whatever the conditional one wrote
                if earlier is not None and not any(isinstance(d, tuple) and d[2] for d in target[1]) and earlier.hit(target):
                    hits.add((node[1], node[2], target[0]))
            return writes
        if kind in ('AST_MODULE', 'AST_GENBLOCK'):
            env = dict(env)
        wrote = []
        for child in node[4]:
            if child[0] in ('AST_PARAMETER', 'AST_LOCALPARAM'):
                value = _ast_value(child[4][0], env) if child[4] else None
                if value is not None:
                    env[_ast_name(child)] = value
                continue
            if child[0] in ('AST_COND', 'AST_CONDX', 'AST_CONDZ'):
                for part in child[4]:
                    if part[0] == 'AST_BLOCK':
                        wrote += walk(part, env, iteration, _Earlier(), size)    # a branch: its own order
                continue
            got = walk(child, env, iteration, earlier if kind != 'AST_CASE' else None, size)
            wrote += got
            if child[0] == 'AST_CASE' and earlier is not None:
                earlier.add(got)
        return wrote

    walk(tree, {}, (), None)
    return sorted(hits)


def nba_order_script(lint_script):
    """the lint script's own front-end lines (same defines, includes and file order), with the parse tree printed"""
    lines = [x for x in lint_script.splitlines() if x.startswith(('verilog_defines ', 'read_verilog '))]
    return '\n'.join(x.replace('read_verilog -defer ', 'read_verilog -defer -dump_ast1 ', 1) for x in lines) + '\n'


def _has_always(kit):
    """any clocked or combinational process in the sources or what they include: without one there is nothing to misorder"""
    dirs = [_kit_path(kit, d) for d in config(kit).get('VERILOG_INCLUDE_DIRS', []) + config(kit).get('SYNTH_INCLUDE_DIRS', [])]
    todo, seen = list(_kit_sources(kit)), set()
    while todo:
        p = Path(todo.pop())
        if p in seen or not p.is_file():
            continue
        seen.add(p)
        text = p.read_text(errors='replace')
        if re.search(r'\balways', text):
            return True
        todo += [d / name for name in re.findall(r'`include\s+"([^"]+)"', text) for d in [p.parent, kit, *dirs]]
    return False


def nba_order_errors(kit, yosys='yosys'):
    """NB1 error lines for a kit whose synthesis frontend is read_verilog; [] for SYNTH_HDL_FRONTEND = slang"""
    if config(kit).get('SYNTH_HDL_FRONTEND') == ['slang'] or not _has_always(kit):
        return []
    ys = kit / 'rtl_lint_nba.ys'
    ys.write_text(nba_order_script(script(kit)))
    r = subprocess.run([yosys, '-s', str(ys)], capture_output=True, text=True, errors='replace')
    if r.returncode:
        return [f'ERROR: NB1 check could not run (yosys rc {r.returncode}): ' + (r.stdout + r.stderr).strip()[-300:]]
    return [f'{p}:{ln}: ERROR: NB1 yosys read_verilog misorders this nonblocking assignment of {name} against an earlier conditional one in the same '
            'branch (export SYNTH_HDL_FRONTEND = slang, or write the assignment before the conditional / as one if-else)'
            for p, ln, name in nba_order_hits(r.stdout)]


def run(kit, yosys='yosys', checkpoint=None):
    out = kit / 'rtl_lint.json'
    try:
        macro_authority = config(kit).get('OT_NATIVE_SRAM_PATHS') == ['1']
        if (kit / 'kit_assembly.json').is_file() or macro_authority:
            (kit / 'kit_assembly_elaborated.json').unlink(missing_ok=True)
        if macro_authority:
            (kit / 'native_sram_paths.json').unlink(missing_ok=True)
        private_mesh = config(kit).get('OT_PRIVATE_HHP_CLOCK_MESH') == ['1']
        if private_mesh:
            import hhp_clock_mesh_role
            hhp_clock_mesh_role.validate_private_request(kit)
            if config(kit).get('OT_RTL_LINT_FLATTEN') == ['1']:
                raise ValueError('private clock role requires its exact hierarchical native source check')
            (kit / 'rtl_lint_elaborated.json').unlink(missing_ok=True)
        ys = kit / 'rtl_lint.ys'
        ys.write_text(script(kit) if checkpoint is None else script(kit, checkpoint=checkpoint))
        receipt = {}
        result = _Result(*yosys_step(kit, ys, yosys, receipt))
        log = result.stdout
        (kit / 'rtl_lint.log').write_text(log)
        dead_undriven = 0
        if result.returncode and dead_undriven_only(log) and config(kit).get('OT_RTL_LINT_FLATTEN') != ['1']:
            # DIE-QC-61 11-01 (default-on): every check problem is an undriven net -> re-check the FLATTENED live design
            # (what ORFS synth sees).  An undriven output of a pruned/parameter-disabled group that the parent leaves
            # open (QC CB ot_qwen_w12_matvec_part x_addr[G*AW-1:NPX*AW], .x_addr() open) disappears; a live undriven
            # net survives opt_clean and still fails check -assert.
            dead_undriven = len(undriven_lines(log))
            ysf = kit / 'rtl_lint_flat.ys'
            ysf.write_text(script(kit, flatten=True))
            result = _Result(*yosys_step(kit, ysf, yosys, receipt))
            log = result.stdout
            (kit / 'rtl_lint_flat.log').write_text(log)
            ys = ysf
        clock_mesh = None
        native_rc = result.returncode
        if config(kit).get('OT_PRIVATE_HHP_CLOCK_MESH') == ['1']:
            import hhp_clock_mesh_role
            # Explicit private certificate is source checked even if native lint passes.
            hhp_clock_mesh_role.validate_private_request(kit)
            elaborated = json.loads((kit / "rtl_lint_elaborated.json").read_text())
            hhp_clock_mesh_role.actual_native_mesh_inventory(kit, elaborated)
            if native_rc:
                clock_mesh = hhp_clock_mesh_role.classify_native_clock_conflict(kit, log, native_rc,
                    json.loads((kit / "rtl_lint_elaborated.json").read_text()))
        assembly_inventory = None
        assembly_elaboration = None
        manifest = kit / 'kit_assembly.json'
        if manifest.is_file():
            # Reuse this frontend's actual elaboration. This is an assembly
            # diagnostic only; ordinary lint and signoff verdicts stay intact.
            try:
                import importlib.util
                module = importlib.util.spec_from_file_location('_kit_assembly', kit / 'kit_assembly.py')
                helper = importlib.util.module_from_spec(module)
                module.loader.exec_module(helper)
                binding = json.loads(manifest.read_text())
                children = [dict(inst=b['instance'], master=b['master']) for b in binding['bindings']]
                assembly_elaboration = json.loads((kit / 'kit_assembly_elaborated.json').read_text())
                assembly_inventory = helper.hierarchy_inventory(assembly_elaboration, config(kit)['DESIGN_NAME'][0], children,
                                                                binding.get('parent_profile'),binding.get('required_instances'))
                declared = binding.get('parent_profile', {}).get('parameters', {})
                actual = config(kit).get('VERILOG_TOP_PARAMS', [])
                actual = dict(zip(actual[::2], actual[1::2]))
                for parameter, value in declared.items():
                    if actual.get(parameter) != str(value):
                        assembly_inventory['problems'].append(f'parent parameter {parameter} differs from selected profile')
            except (OSError, ValueError, KeyError, TypeError, ImportError) as error:
                assembly_inventory = dict(status='NOT RUN', reason=str(error))
            (kit / 'kit_hierarchy.json').write_text(json.dumps(assembly_inventory, indent=1) + '\n')
        effective_rc = 0 if clock_mesh is not None else native_rc
        native_macros = None
        if macro_authority and not effective_rc:
            import importlib.util
            module = importlib.util.spec_from_file_location('_native_sram_paths', kit / 'native_sram_paths.py')
            helper = importlib.util.module_from_spec(module)
            module.loader.exec_module(helper)
            if assembly_elaboration is None:
                assembly_elaboration = json.loads((kit / 'kit_assembly_elaborated.json').read_text())
            native_macros = helper.apply(kit, assembly_elaboration, config(kit)['DESIGN_NAME'][0])
        cast = yosys_cast_scan(_kit_sources(kit))
        cast_errors = [f'{p}:{ln}: ERROR: {rule} yosys read_verilog -sv mis-elaborates this cast form '
                       f'(put the cast in its own named sized wire): {sn}' for p, hs in sorted(cast.items()) for ln, rule, sn in hs]
        cell_errors = mapped_cell_errors(kit)
        cast_errors = cell_errors + cast_errors
        nba = nba_order_errors(kit, yosys) if not effective_rc else []   # a failing lint already stops the kit
        cast_errors += nba
        record = dict(verdict='PASS' if effective_rc == 0 and not cast_errors else 'FAIL', rc=effective_rc,
                      mapped_cell_types=len(mapped_cells(_kit_sources(kit))),
                      top_params=config(kit).get('VERILOG_TOP_PARAMS', []),
                      **({'kit_assembly': assembly_inventory} if assembly_inventory is not None else {}),
                      **({'native_sram_paths': native_macros} if native_macros is not None else {}),
                      errors=([] if clock_mesh is not None else re.findall(r'^.*\bERROR:.*$', log, re.M)) + cast_errors, yosys_cast=len(cast_errors) - len(nba), nba_order=len(nba),
                      **({'private_clock_mesh': clock_mesh, 'native_check_rc': native_rc,
                          'native_errors': re.findall(r'^.*\bERROR:.*$', log, re.M)} if clock_mesh is not None else {}),
                      **({'flat_recheck_dead_undriven': dead_undriven} if dead_undriven else {}),
                      **receipt, command=[yosys, '-q', '-s', str(ys)])
    except (OSError, ValueError, KeyError, TypeError, ImportError) as error:
        record = dict(verdict='NOT RUN', rc=2, errors=[str(error)])
    if isinstance(record.get('rc'), int) and record['rc'] < 0:
        # S81-OTHERFAIL-1 11-07: yosys killed by a signal (host earlyoom SIGTERM at 3% memory) is not a lint verdict
        record.update(verdict='KILLED', signal=-record['rc'])
    out.write_text(json.dumps(record, indent=1) + '\n')
    print('RTL_LINT', record['verdict'], 'errors', len(record['errors']))
    if record['verdict'] == 'KILLED':
        print(f"RTL_LINT KILLED yosys signal {record['signal']} (host memory; not a design result)")
        return 75
    return 0 if record['verdict'] == 'PASS' else 1


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kit', type=Path, nargs='?')
    parser.add_argument('--yosys', default='yosys')
    parser.add_argument('--gen-lint-state', action='store_true', help='GEN-LINT-JOIN: print PASS/PENDING/FAIL for the kit, exit 0/2/1')
    parser.add_argument('--expect', help='the RTL hash the verdict must carry')
    parser.add_argument('--rtl-hash', action='store_true', help='print the RTL hash of the kit (GEN-LINT-JOIN)')
    parser.add_argument('--scan', nargs='+', metavar='SRC', help='only report YC1/YC2 cast forms in these sources')
    args = parser.parse_args()
    if args.gen_lint_state:
        code, text = gen_lint_state(args.kit.resolve(), args.expect)
        print(('PASS' if code == 0 else 'PENDING' if code == 2 else 'FAIL') + ' ' + text)
        raise SystemExit(code)
    if args.rtl_hash:
        print(rtl_hash(args.kit.resolve()))
        raise SystemExit(0)
    if args.scan:
        hits = yosys_cast_scan(args.scan)
        for p, hs in sorted(hits.items()):
            for ln, rule, sn in hs:
                print(f'{p}:{ln}\t{rule}\t{sn}')
        raise SystemExit(1 if hits else 0)
    raise SystemExit(run(args.kit.resolve(), args.yosys))
