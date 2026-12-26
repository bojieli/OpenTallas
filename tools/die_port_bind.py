#!/usr/bin/env python3
"""die_port_bind: does a generated die netlist bind to REAL RTL?  (owner rule 2026-10-14 08:05 PT, "NO STUBS": every die
target -- Qwen compute die, Qwen KV/system die, S81, HBM -- must pass this before a die result counts.)

Input: the die's structural netlist (die.v of a die kit, or a die_top_lint top) and the RTL that is meant to implement
every master (default: every *.sv / *.v under rtl/, minus test benches; plus --rtl-file / -f lists for generated glue,
macro behavioural models etc.).  For every instance of the die top:

  * BIND     the master has exactly one RTL module definition (no definition = UNBOUND; several different headers =
             AMBIGUOUS unless --prefer picks the file);
  * STUB     the module has no behaviour: no always / assign of a non-constant / child instance (a pin-only shell,
             black box, placeholder or tie-off module).  A hard-macro model is allowed only as a CHILD of real RTL
             (--allow-model MODULE: e.g. an analog PHY or a ROM bit array) -- the die master itself must be real;
  * PORTS    every port the die connects exists in the RTL (DIE_PORT_NOT_IN_RTL), every RTL input is connected
             (INPUT_UNCONNECTED), no input bit is tied to a constant / 'z by the die (INPUT_TIED), outputs left open are
             listed and fail (OUTPUT_OPEN);
  * WIDTHS   die connection width == RTL port width evaluated with the INSTANCE's parameter overrides (#(...)) over the
             module's defaults (WIDTH_MISMATCH);
  * PADS     DEDUPE (owner rule 19:50 10-15, fewer distinct tiles): a standard master used below its width may tie its
             DECLARED spare input bits low (--pad-file / DIE_V.pads.json, per master with a reason and per-port bit ranges
             or a logical width); undeclared ties, ties high and 'z stay INPUT_TIED.  A declaration on an OUTPUT port
             (TOK-S81-GAPS/SVCP 10-19) names spare output bits by the same rule: those bits may stay open / unread
             (a role-unused face of a hardened-once master, lane padding), counted as spare_out_bits; an undeclared
             open output port is OUTPUT_OPEN and an undeclared driven bit nothing reads is unread_net_bits (fail);
  * NETS     bit-level: every die-net bit read by an input has exactly one driver (an output port of a bound instance or a
             top input) -- UNDRIVEN / MULTI_DRIVEN.

Exit 0 only when every error count is zero. Outputs must reach a die input or a top output.  JSON record with --out.

    python3 tools/die_port_bind.py DIE_V [--top dsfd_die] [--rtl-root rtl ...] [--rtl-file F ...] [-f FILELIST ...]
                                   [--define NAME ...] [--allow-model MODULE ...] [--prefer FILE ...] --out JSON
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = 'opentallas.die_port_bind.v2'


# ------------------------------------------------------------------------------------------------ text helpers
def _lexical_mask(text: str, strings=False) -> str:
    """Blank comments (and optionally strings), preserving offsets and newlines."""
    chars = list(text)
    i = 0
    while i < len(text):
        start = i
        if text[i] == "\\":
            # Escaped identifiers end at whitespace; comment markers inside
            # their spelling are not lexical comments.
            i += 1
            while i < len(text) and not text[i].isspace():
                i += 1
            continue
        if text[i] == '"':
            i += 1
            while i < len(text):
                if text[i] == "\\":
                    i += 2
                elif text[i] == '"':
                    i += 1
                    break
                else:
                    i += 1
            else:
                raise ValueError('unterminated SystemVerilog string')
            blank = strings
        elif text.startswith('//', i):
            end = text.find('\n', i)
            i = len(text) if end < 0 else end
            blank = True
        elif text.startswith('/*', i):
            end = text.find('*/', i + 2)
            if end < 0:
                raise ValueError('unterminated SystemVerilog comment')
            i = end + 2
            blank = True
        else:
            i += 1
            continue
        if blank:
            chars[start:i] = ['\n' if c == '\n' else ' ' for c in text[start:i]]
    return ''.join(chars)


def strip_comments(t: str) -> str:
    return _lexical_mask(t)


def _closing_paren(text, start):
    masked = _lexical_mask(text, strings=True)
    depth = 0
    for i in range(start, len(masked)):
        if masked[i] == '(':
            depth += 1
        elif masked[i] == ')':
            depth -= 1
            if depth == 0:
                return i
    raise ValueError('unterminated SystemVerilog module header')


def _closing_paren_masked(masked, start):
    """_closing_paren on text that is ALREADY lexically masked (instantiated(): the body was masked once).  Same result;
    _closing_paren re-masks the whole text on every call, which made the child closure quadratic in a module body
    (S81-G8 10-21: a frame view netlist with thousands of #( instances spent 3-4 h of the die strict bind in here)."""
    depth = 0
    for i in range(start, len(masked)):
        c = masked[i]
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0:
                return i
    raise ValueError('unterminated SystemVerilog module header')


def preprocess(t: str, defines: dict) -> str:
    """`define / `ifdef / `ifndef / `elsif / `else / `endif (nested); `include and other directives dropped."""
    out, stack = [], []          # stack of (taking, any_taken)
    for line in t.split('\n'):
        s = line.strip()
        m = re.match(r'`(ifdef|ifndef|elsif|else|endif|define|undef|include|timescale|default_nettype|resetall)\b\s*(\w*)\s*(.*)', s)
        live = all(x[0] for x in stack)
        if not m:
            out.append(line if live else '')
            continue
        d, name, rest = m.groups()
        if d in ('ifdef', 'ifndef'):
            c = (name in defines) == (d == 'ifdef')
            stack.append([c, c])
        elif d == 'elsif':
            top = stack[-1]
            c = (not top[1]) and name in defines
            top[0] = c; top[1] = top[1] or c
        elif d == 'else':
            top = stack[-1]
            top[0] = not top[1]; top[1] = True
        elif d == 'endif':
            stack.pop()
        elif d == 'define' and live:
            defines[name] = rest.strip()
        elif d == 'undef' and live:
            defines.pop(name, None)
        out.append('')
    t = '\n'.join(out)
    # simple object-like macro use (`NAME) -> its text
    for _ in range(3):
        t2 = re.sub(r'`(\w+)', lambda m: defines.get(m.group(1), m.group(0)), t)
        if t2 == t:
            break
        t = t2
    return t


# ------------------------------------------------------------------------------------------------ expressions
def _clog2(x):
    x = int(x)
    return 0 if x <= 1 else (x - 1).bit_length()


def _split_top(expr, ch):
    depth = 0
    for i, c in enumerate(expr):
        if c in '([{':
            depth += 1
        elif c in ')]}':
            depth -= 1
        elif c == ch and depth == 0:
            return i
    return -1


def _ternary(e: str) -> str:
    """Verilog ?: -> Python conditional expressions, at every nesting level (inside parentheses too)"""
    e = e.strip()
    q = _split_top(e, '?')
    if q >= 0:
        rest = e[q + 1:]
        # the ':' that matches this '?' (nested ternaries in the false arm are right-associative)
        depth, nest, col = 0, 0, -1
        for i, c in enumerate(rest):
            if c in '([{':
                depth += 1
            elif c in ')]}':
                depth -= 1
            elif depth == 0 and c == '?':
                nest += 1
            elif depth == 0 and c == ':':
                if nest == 0:
                    col = i
                    break
                nest -= 1
        if col >= 0:
            return f'(({_ternary(rest[:col])}) if ({_ternary(e[:q])}) else ({_ternary(rest[col + 1:])}))'
    out, i = [], 0
    while i < len(e):                       # recurse into each top-level parenthesised group
        if e[i] == '(':
            depth, k = 0, i
            while k < len(e):
                if e[k] == '(':
                    depth += 1
                elif e[k] == ')':
                    depth -= 1
                    if depth == 0:
                        break
                k += 1
            out.append('(' + _ternary(e[i + 1:k]) + ')')
            i = k + 1
        else:
            out.append(e[i]); i += 1
    return ''.join(out)


def to_py(expr: str) -> str:
    e = _ternary(expr)
    e = re.sub(r"(\d+)?'[sS]?([dDhHbBoO])([0-9a-fA-F_xXzZ]+)",
               lambda m: str(int(m.group(3).replace('_', '').replace('x', '0').replace('X', '0').replace('z', '0')
                                 .replace('Z', '0'), {'d': 10, 'h': 16, 'b': 2, 'o': 8}[m.group(2).lower()])), e)
    e = e.replace('$clog2', '_clog2').replace('&&', ' and ').replace('||', ' or ')
    e = re.sub(r'!(?!=)', ' not ', e)
    e = re.sub(r'(?<![<>!=/])/(?!/)', '//', e)
    return e


def ev(expr: str, env: dict):
    try:
        return int(eval(to_py(expr), {'_clog2': _clog2, '__builtins__': {}}, dict(env)))
    except Exception:
        return None


LOGIC_FREE_STUB = False   # --logic-free-stub (HEAD-RTL-4)
# ------------------------------------------------------------------------------------------------ RTL modules
class Module:
    def __init__(self, name, path, params, ports, body, order):
        self.name, self.path, self.params, self.ports, self.body, self.order = name, path, params, ports, body, order
        self._kind = None
        self.stub_reason = None
        self.alts = []                 # every OTHER definition of this name (rtl_index), for the KITPARAM resolution
        self.pref_rank = None          # rank in the prefer list (None: not a preferred file)
        self.alt_file = False          # from --alt-file: indexed for KITPARAM only, never the default definition

    def env(self, overrides=None):
        env = {}
        ov = dict(overrides or {})
        for _ in range(6):
            for k, v in self.params.items():
                if k in ov:
                    x = ev(str(ov[k]), env) if not isinstance(ov[k], int) else ov[k]
                else:
                    x = ev(v, env)
                if x is not None:
                    env[k] = x
        return env

    def width(self, port, env):
        d, rng = self.ports[port]
        if not rng:
            return 1
        tot = 1
        for r in rng:
            hi, lo = r
            a, b = ev(hi, env), ev(lo, env)
            if a is None or b is None:
                return None
            tot *= abs(a - b) + 1
        return tot

    def children(self, idx):
        out = set()
        # `begin : g_x  child ...` (S81-LBGAP G6 10-18): the generate label is skipped, else its name was taken and the
        # child after it lost (ot_v41_segtree6 / ot_s81sl_xr3 / ot_s81sl_aq12x missing from the elab closure)
        for m in re.finditer(r'(?:^|;|\bbegin\b|\bend\b|\)|:)\s*(\w+)', _unlabel(self.body), re.M):
            if m.group(1) in idx and m.group(1) != self.name:
                out.add(m.group(1))
        return out

    def kind(self, idx):
        """real | stub (no behaviour).  Behaviour = an always block, a continuous assign of a non-constant, a
        generate-for / function-driven assign, or an instance of another known module."""
        if self._kind is not None:
            return self._kind
        # a macro between master and instance name (`child `MUTP u_x (...)`, e.g. dsdv_gunit's `DSDV_GU_MUT) hid real
        # instances from the regex below (S81-BIND3 10-17: dsdv_gunit reported STUB) -> drop `macro tokens first
        b = re.sub(r'`\w+', ' ', self.body)
        # SELF INSTANCE (HEAD-RTL-4 10-26, COORD ruling HEAD-RTL-3 ASK3, fail closed): a module that instantiates its OWN
        # name WITHOUT a parameter override can never elaborate (unbounded recursion).  It is the shape gen.py rtl emits
        # when the plan names the wrapper and its content provider alike and the provider is missing (canonical s81_head:
        # `ot_s81hd_ctl u_core (...)` inside module ot_s81hd_ctl): the wrapper's own reset relays / wiring made it 'real'
        # although no content exists.  A parameterised self instance (`m #(...) u (...)`, recursive generate) stays allowed.
        if re.search(r'(?:^|;|\bbegin\b|\bend\b|\))\s*' + re.escape(self.name) + r'\s+[A-Za-z_]\w*\s*\(', b, re.M):
            self._kind = 'stub'; self.stub_reason = 'self_instance'; return 'stub'
        if re.search(r'\balways(_ff|_comb|_latch)?\b', b) or re.search(r'\binitial\b[^;]*\$readmem', b):
            self._kind = 'real'; return 'real'
        # LOGIC-FREE (HEAD-RTL-4): an assign whose right side is only nets / bit selects / concatenations (no operator,
        # no function call) is wiring, not behaviour; a module whose only "behaviour" is such wiring is a STUB.  Opt-in
        # (--logic-free-stub, tools/s81_head/head_die_portbind.py passes it) until the other dies' binds are re-censused:
        # pure-wiring masters / fixtures elsewhere were 'real' so far (tools/tests/test_die_bind_unread_manifest producer).
        wiring = False
        for m in re.finditer(r'\bassign\b([^;]*)=([^;]*);', b):
            rhs = m.group(2).strip()
            if not re.fullmatch(r"[\s{}(),\d'bBhHdDoOxXzZ_]*", rhs):
                if LOGIC_FREE_STUB and re.fullmatch(r"[\s{},\w']*", re.sub(r'\[[^\]]*\]', '', rhs)):
                    wiring = True
                    continue
                self._kind = 'real'; return 'real'
        # (?:^|;): a one-line module ('module m (...); child #(..) u (...); endmodule') has its body start at ';'
        for m in re.finditer(r'(?:^|;)\s*(\w+)\s*(#\s*\(.*?\)\s*)?\w+\s*\(', b, re.M | re.S):
            if m.group(1) in idx and m.group(1) != self.name:
                self._kind = 'real'; return 'real'
        # gate primitives count as behaviour (a hand netlist)
        if re.search(r'^\s*(and|or|nand|nor|xor|xnor|not|buf|bufif[01])\s+\w*\s*\(', b, re.M):
            self._kind = 'real'; return 'real'
        self._kind = 'stub'; self.stub_reason = 'logic_free_wiring' if wiring else 'no_behaviour'
        return 'stub'


def _range_colon(x):
    """Index of the msb:lsb colon of one packed range: the first ':' outside parentheses that does not close a
    ternary ('[((N>0)?N:1)-1:0]' splits at the last colon, not inside the conditional)."""
    depth = tern = 0
    for i, c in enumerate(x):
        if c in '([{':
            depth += 1
        elif c in ')]}':
            depth -= 1
        elif depth == 0 and c == '?':
            tern += 1
        elif depth == 0 and c == ':':
            if tern:
                tern -= 1
            else:
                return i
    return -1


def _parse_ranges(s):
    out = []
    for x in re.findall(r'\[((?:[^\[\]]|\[[^\]]*\])+)\]', s or ''):
        i = _range_colon(x)
        out.append((x[:i], x[i + 1:]) if i >= 0 else (x, x))
    return out


DIRECTIVE = re.compile(r'`(?:ifn?def|elsif)\s+\w+|`(?:else|endif)(?!\w)')


def parse_modules(text: str, path: str):
    """every module of the text.  A header's `ifdef / `endif words are taken out before its lists are split at commas (12-26, QC-REBUILD-A: the port
    in front of such a line was dropped, so a bind never saw it open): ports of every branch are listed; port_branches names those declared differently."""
    text = strip_comments(text)
    masked = _lexical_mask(text, strings=True)
    mods = []
    for m in re.finditer(r'\bmodule\s+(\w+)\s*', masked):
        name = m.group(1)
        em = re.search(r'\bendmodule\b', masked[m.end():])
        end = m.end() + em.start() if em else -1
        if end < 0:
            continue
        seg = text[m.end():end]
        params = {}
        i = 0
        if seg.lstrip().startswith('#'):
            j = seg.find('(')
            k = _closing_paren(seg, j)
            plist = DIRECTIVE.sub(' ', seg[j + 1:k])
            for item in _split_commas(plist):
                pm = re.match(r'\s*(?:parameter|localparam)?\s*(?:(?:integer|int|logic|bit|signed|unsigned|real|string)\b\s*|\[[^\]]*\]\s*)*(\w+)\s*=\s*(.+)$', item.strip(), re.S)
                if pm:
                    params[pm.group(1)] = pm.group(2).strip()
            i = k + 1
        j = seg.find('(', i)
        semi = seg.find(';', i)
        ports, order, port_errors, branches = {}, [], [], set()
        if j >= 0 and (semi < 0 or j < semi):
            k = _closing_paren(seg, j)
            plist = DIRECTIVE.sub(' ', seg[j + 1:k])
            body = seg[k + 1:]
            cur = (None, [])
            for item in _split_commas(plist):
                it = item.strip()
                if not it:
                    continue
                pm = re.match(r'(input|output|inout)?\s*(wire|reg|logic|var)?\s*(signed|unsigned)?\s*((?:\[[^\]]+\]\s*)*)\s*(\\\S+|\w+)\s*((?:\[[^\]]+\]\s*)*)$', it, re.S)
                if not pm:
                    port_errors.append(it)
                    continue
                d, _, _, pr, pn, ur = pm.groups()
                if d:
                    cur = (d, _parse_ranges(pr) + _parse_ranges(ur))
                elif pr:
                    cur = (cur[0], _parse_ranges(pr) + _parse_ranges(ur))
                new = cur if d or pr or cur[0] else (None, [])
                if pn in ports:
                    if ports[pn] != new:
                        branches.add(pn)
                else:
                    order.append(pn)
                ports[pn] = new
        else:
            body = seg[i:]
        # Declaration keywords inside strings must not resolve non-ANSI ports.
        body_masked = _lexical_mask(body, strings=True)
        # localparams / body parameters (non-ANSI parameter declarations)
        localparams = set()            # HEAD-RTL-5: not overridable -> not part of the elaboration interface (_iface)
        for pm in re.finditer(r'\b(parameter|localparam)\s+(?:(?:integer|int|string|logic|bit|real|signed|unsigned)\s+|\[[^\]]*\]\s*)*([^;]+);', body_masked):
            for item in _split_commas(body[pm.start(2):pm.end(2)]):          # a declaration list: localparam A = .., B = .., C = ..;
                im = re.match(r'\s*(\w+)\s*=\s*(.+)$', item, re.S)
                if im:
                    if pm.group(1) == 'localparam' and im.group(1) not in params:
                        localparams.add(im.group(1))
                    params.setdefault(im.group(1), im.group(2).strip())
        # non-ANSI port declarations in the body
        for pm in re.finditer(r'\b(input|output|inout)\s+(?:wire\s+|reg\s+|logic\s+)?(?:signed\s+)?((?:\[[^\]]+\]\s*)*)([^;]+);', body_masked):
            for pn in _split_commas(pm.group(3)):
                pn = pn.strip().split('=')[0].strip()
                if pn in ports and ports[pn][0] is None:
                    ports[pn] = (pm.group(1), _parse_ranges(pm.group(2)))
        parsed = Module(name, path, params, ports, body, order)
        parsed.localparams = localparams
        parsed.port_parse_errors = port_errors
        parsed.port_branches = branches
        mods.append(parsed)
    return mods


def _split_commas(s):
    out, depth, cur = [], 0, []
    masked = _lexical_mask(s, strings=True)
    for i, c in enumerate(s):
        token = masked[i]
        if token in '([{':
            depth += 1
        elif token in ')]}':
            depth -= 1
        if token == ',' and depth == 0:
            out.append(''.join(cur)); cur = []
        else:
            cur.append(c)
    out.append(''.join(cur))
    return out


def rtl_index(roots, files, defines, prefer, variants=None, alt_files=()):
    """-> ({name: chosen Module}, {name: [paths]} ambiguous first picks).  DIE-HBM-97 11-09: `alt_files` are indexed
    as ALTERNATE definitions only: they never replace a definition found in the roots / files (no prefer rank, no
    variant or ambiguity record), a name defined only there resolves to it, and child_closure's KITPARAM rule may use
    them for an instance whose named parameters the chosen definition does not declare.  Every chosen Module carries
    .alts (its other definitions) and .pref_rank."""
    idx = defaultdict(list)
    alt_idx = defaultdict(list)
    paths = []
    for r in roots:
        rp = (ROOT / r) if not Path(r).is_absolute() else Path(r)
        for p in sorted(list(rp.rglob('*.sv')) + list(rp.rglob('*.v'))):
            s = str(p)
            if ('/test/' in s or '/tests/' in s or p.name.startswith('tb_') or p.name.endswith('_bb.v')
                    or (p.name.startswith('tb') and p.name[2:3] in '_.')):
                continue
            paths.append(p)
    paths += [Path(f) if Path(f).is_absolute() else ROOT / f for f in files]
    for p in paths:
        try:
            t = p.read_text(errors='replace')
        except Exception:
            continue
        if 'module' not in t:
            continue
        t = preprocess(strip_comments(t), dict(defines))
        for mod in parse_modules(t, str(p)):
            idx[mod.name].append(mod)
    seen_p = {str(Path(p).resolve()) for p in paths}
    for f in alt_files:
        p = Path(f) if Path(f).is_absolute() else ROOT / f
        if str(p.resolve()) in seen_p:
            continue
        seen_p.add(str(p.resolve()))
        try:
            t = p.read_text(errors='replace')
        except Exception:
            continue
        t = preprocess(strip_comments(t), dict(defines))
        for mod in parse_modules(t, str(p)):
            mod.alt_file = True
            alt_idx[mod.name].append(mod)
    pref = {}                          # path -> rank: a LATER prefer entry wins (as before: pd[-1])
    for i, f in enumerate(prefer):
        pref[str(Path(f).resolve())] = i
    for defs in list(idx.values()) + list(alt_idx.values()):
        for d in defs:
            d.pref_rank = pref.get(str(Path(d.path).resolve()))
    out, amb = {}, {}
    for name in [n for n in alt_idx if n not in idx]:
        out[name] = alt_idx[name][0]
        out[name].alts = alt_idx[name][1:]
    for name, defs in idx.items():
        pd = [d for d in defs if str(Path(d.path).resolve()) in pref]
        if pd:
            out[name] = max(pd, key=lambda d: pref[str(Path(d.path).resolve())])
            out[name].alts = [d for d in defs if d is not out[name]] + alt_idx.get(name, [])
            _record_variants(variants, name, out[name], defs, 'prefer')
            continue
        # S81-LBGAP G6 (10-18): a hard-macro behavioural model resolves to the macro library (MACRO_DIRS order, the r2c2
        # _v2 generation first), never to a pinned / simulation copy under rtl/ or physical/**/rtl that happened to sort
        # first
        mm = sorted((d for d in defs if _macro_rank(d.path) is not None), key=lambda d: _macro_rank(d.path))
        if mm:
            out[name] = mm[0]
            out[name].alts = [d for d in defs if d is not out[name]] + alt_idx.get(name, [])
            _record_variants(variants, name, out[name], defs, 'macro_dir')
            continue
        sigs = {tuple(sorted((k, v[0]) for k, v in d.ports.items())) for d in defs}
        out[name] = defs[0]
        out[name].alts = defs[1:] + alt_idx.get(name, [])
        if len(sigs) > 1:
            amb[name] = sorted({d.path for d in defs})
        _record_variants(variants, name, out[name], defs, 'first')
    return out, amb


MACRO_DIRS = ('physical/asap7_memory_macros_v2', 'physical/asap7_memory_macros')


def _macro_rank(path):
    s = str(path)
    for i, d in enumerate(MACRO_DIRS):
        if f'/{d}/' in s or s.startswith(d + '/'):
            return i
    return None


def _body_key(mod):
    return re.sub(r'\s+', ' ', mod.body).strip()


def _record_variants(variants, name, chosen, defs, by):
    """variants[name] = the choice + every OTHER definition whose text differs from the chosen one (S81-LBGAP G6/G7:
    a duplicated module name used to resolve silently to the first file -- base ot_v41_rom_elem_w10.sv instead of the
    _rne_wake_prepare variant the frames are built from)"""
    if variants is None or len(defs) < 2:
        return
    ck = _body_key(chosen)
    others = [d for d in defs if d is not chosen and _body_key(d) != ck]
    if others:
        variants[name] = dict(chosen=chosen.path, by=by, differ=sorted({d.path for d in others}),
                              iface_differ=sorted({d.path for d in others if _iface(d) != _iface(chosen)}))


def _iface(mod):
    """the elaboration interface: port names + directions and parameter names (a parameter override naming a parameter
    only one variant has = Verilator PINNOTFOUND, e.g. GRADUAL_RNE on ot_v41_rom_elem_w10).  HEAD-RTL-5: body
    localparams are not overridable, so they are not interface (a macro's behavioural model and its _bb.v abstract have
    the same pins; the model's WORDS/BITS localparams made them 'differ')"""
    lp = getattr(mod, 'localparams', set())
    return (tuple(sorted((k, v[0]) for k, v in mod.ports.items())), tuple(sorted(k for k in mod.params if k not in lp)))


# ------------------------------------------------------------------------------------------------ die netlist
class Conn:
    __slots__ = ('bits',)

    def __init__(self, bits):
        self.bits = bits           # list of (net, bit) MSB-first, or ('CONST', v) / ('Z', None)


class _Conns(dict):
    """named connections of one instance; .dups lists every port connected more than once (DUPLICATE_PORT)."""
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.dups = []


def parse_die(path, top=None):
    t = strip_comments(Path(path).read_text(errors='replace'))
    mods = list(re.finditer(r'\bmodule\s+(\w+)', t))
    if top:
        mm = [m for m in mods if m.group(1) == top]
        if not mm:
            raise SystemExit(f'die_port_bind: top {top} not in {path}')
        m0 = mm[0]
    else:
        m0 = mods[-1] if len(mods) > 1 else mods[0]
    end = t.find('endmodule', m0.end())
    body = t[m0.end():end]
    hdr_end = body.find(';')
    hdr, rest = body[:hdr_end], body[hdr_end + 1:]
    nets, tin, tout = {}, set(), set()
    insts = []
    for st in rest.split(';'):
        s = st.strip()
        if not s:
            continue
        m = re.match(r'(input|output|inout|wire|reg|logic|tri)\s+(?:wire\s+|logic\s+)?((?:\[[^\]]+\]\s*)?)(.*)$', s, re.S)
        if m:
            rng = re.match(r'\[\s*(\d+)\s*:\s*(\d+)\s*\]', m.group(2) or '')
            w = abs(int(rng.group(1)) - int(rng.group(2))) + 1 if rng else 1
            lo = min(int(rng.group(1)), int(rng.group(2))) if rng else 0
            for n in _split_commas(m.group(3)):
                n = n.strip()
                if n:
                    nets[n] = (w, lo)
                    if m.group(1) == 'input':
                        tin.add(n)
                    elif m.group(1) == 'output':
                        tout.add(n)
            continue
        if s.startswith('assign'):
            insts.append(('__assign__', s, {}, {}))
            continue
        m = re.match(r'(\\\S+|\w+)\s*(#\s*\((.*?)\)\s*)?(\\\S+\s|\w+)\s*\((.*)\)\s*$', s, re.S)
        if not m:
            continue
        mst, _, prm, inst, conns = m.groups()
        params = {}
        if prm:
            for pm in re.finditer(r'\.(\w+)\s*\(([^()]*(?:\([^()]*\))?[^()]*)\)', prm):
                params[pm.group(1)] = pm.group(2).strip()
        cm = _Conns()
        for c in _named_conns(conns):
            if c[0] in cm:                       # a port named twice: Verilog keeps one silently -- always a GEN bug
                cm.dups.append(c[0])
            cm[c[0]] = c[1]
        insts.append((mst, inst.strip(), params, cm))
    _ansi_header_ports(hdr, nets, tin, tout)
    return nets, tin, tout, insts


def _ansi_header_ports(hdr, nets, tin, tout):
    """DIE-HEAD-3: ANSI die-top header `module top (input wire [543:0] x, output wire y, ...)` (gen_rtl native tops).
    The body-declaration loop above only sees non-ANSI ports, so header ports were UNDECL: every `.clk(clk)` counted as
    UNPARSED and a [543:0] top port bound as 1 bit (WIDTH_MISMATCH 1 vs 544).  A non-ANSI header (bare names) adds
    nothing here; a direction carries over to following bare names, as in Verilog-2001."""
    h = hdr.strip()
    if h.startswith('#'):
        p0 = h.find('(')
        h = h[_closing_paren(h, p0) + 1:].strip() if p0 >= 0 else h
    if not h.startswith('('):
        return
    inner = h[1:h.rfind(')')] if ')' in h else h[1:]
    d = w = lo = None
    for item in _split_commas(inner):
        m = re.match(r'\s*(input|output|inout)\b\s*(?:(?:wire|logic|reg|tri)\b)?\s*(?:signed\b)?\s*((?:\[[^\]]+\]\s*)?)(\\\S+|\w+)\s*$', item, re.S)
        if m:
            d = m.group(1)
            rng = re.match(r'\[\s*(\d+)\s*:\s*(\d+)\s*\]', m.group(2) or '')
            w = abs(int(rng.group(1)) - int(rng.group(2))) + 1 if rng else 1
            lo = min(int(rng.group(1)), int(rng.group(2))) if rng else 0
            n = m.group(3)
        elif d is not None and re.fullmatch(r'\s*(\\\S+|\w+)\s*', item):
            n = item.strip()
        else:
            continue
        nets[n] = (w, lo)
        if d == 'input':
            tin.add(n)
        elif d == 'output':
            tout.add(n)


def _named_conns(s):
    i, n = 0, len(s)
    while i < n:
        j = s.find('.', i)
        if j < 0:
            return
        k = j + 1
        if k < n and s[k] == '\\':
            e = k
            while e < n and not s[e].isspace():
                e += 1
            name = s[k:e]
            k = e
        else:
            mm = re.match(r'\w+', s[k:])
            if not mm:
                i = k; continue
            name = mm.group(0); k += len(name)
        while k < n and s[k].isspace():
            k += 1
        if k >= n or s[k] != '(':
            i = k; continue
        depth, e = 0, k
        while e < n:
            if s[e] == '(':
                depth += 1
            elif s[e] == ')':
                depth -= 1
                if depth == 0:
                    break
            e += 1
        yield name, s[k + 1:e].strip()
        i = e + 1


def expr_bits(expr, nets):
    """die connection expression -> list of bits MSB-first: (net, i) | ('CONST', b) | ('Z', None); None = unparsable."""
    e = expr.strip()
    if not e:
        return []
    if e.startswith('{') and e.endswith('}'):
        inner = e[1:-1].strip()
        rep = re.match(r'(\d+)\s*\{(.*)\}$', inner, re.S)
        if rep:
            b = expr_bits('{' + rep.group(2) + '}', nets)
            return None if b is None else b * int(rep.group(1))
        out = []
        for part in _split_commas(inner):
            b = expr_bits(part, nets)
            if b is None:
                return None
            out += b
        return out
    m = re.fullmatch(r"(\d+)'[sS]?([bBhHdDoO])([0-9a-fA-F_xXzZ?]+)", e)
    if m:
        w = int(m.group(1)); base = m.group(2).lower(); v = m.group(3).replace('_', '')
        if set(v.lower()) <= {'z', '?'}:
            return [('Z', None)] * w
        val = int(re.sub('[xXzZ?]', '0', v), {'b': 2, 'h': 16, 'd': 10, 'o': 8}[base])
        return [('CONST', (val >> (w - 1 - i)) & 1) for i in range(w)]
    if re.fullmatch(r"'[01zZxX]|\d+", e):
        return [('CONST', 0)]
    m = re.fullmatch(r'(\\\S+|\w+)\s*(?:\[\s*(\d+)\s*(?::\s*(\d+)\s*)?\])?', e)
    if m:
        n = m.group(1)
        if n not in nets:
            return [('UNDECL', n)]
        w, lo = nets[n]
        if m.group(2) is None:
            return [(n, i) for i in range(lo + w - 1, lo - 1, -1)]
        a = int(m.group(2)); b = int(m.group(3)) if m.group(3) is not None else a
        step = -1 if a >= b else 1
        return [(n, i) for i in range(a, b + step, step)]
    return None


# ------------------------------------------------------------------------------------------------ check
def pad_bits(spec, width):
    """port-relative bit indexes (LSB = 0) a PAD declaration covers: [[lo, hi], ...] or {"logical_width": L} (bits
    L .. width-1)"""
    if isinstance(spec, dict):
        L = int(spec["logical_width"])
        return set(range(L, width if width is not None else L))
    out = set()
    for lo, hi in spec:
        out |= set(range(min(int(lo), int(hi)), max(int(lo), int(hi)) + 1))
    return out


def load_pads(obj):
    """{"pads": {master: {"reason": str, "ports": {port: [[lo, hi], ...] | {"logical_width": L}}}}} ->
    Optional "instances" entries add master/reason/ports per instance and load as (master, port, instance).
    The instance entry takes precedence over a master entry, keeping mixed logical widths independent.
    DEDUPE padding (main f041848a1, owner rule 19:50 'fewer distinct tiles'): a standard master
    replicated at a smaller logical width ties its spare INPUT bits low and leaves its spare OUTPUT bits open; only the
    declared bits may be tied (to 0), everything else stays INPUT_TIED.  A master entry without a reason is refused."""
    pads = {}
    master_map = obj.get("pads", {}) if "instances" in obj else obj.get("pads", obj)
    for mst, ent in master_map.items():
        if not isinstance(ent, dict) or not str(ent.get("reason", "")).strip() or not isinstance(ent.get("ports"), dict):
            raise SystemExit(f"die_port_bind: pad declaration for {mst} needs a reason and a ports map")
        for pn, spec in ent["ports"].items():
            pads[(mst, pn)] = spec
    for inst, ent in obj.get("instances", {}).items():
        if (not isinstance(ent, dict) or not str(ent.get("reason", "")).strip()
                or not isinstance(ent.get("ports"), dict) or not ent.get("master")):
            raise SystemExit(f"die_port_bind: instance pad declaration for {inst} needs master, reason and ports")
        for pn, spec in ent["ports"].items():
            pads[(ent["master"], pn, inst)] = spec
    return pads


FUNC_OPENS_CONTRACTS = ('relay_zero_tail_contract', 'pvw_residual_contract', 'misc_unused_contract',
                        'open_tail_contract', 'landing_tie_contract')


def validate_derived_pad_contracts(doc, die_v, mparams=None, idx=None, root=ROOT):
    """Keep generated role exceptions bound when the actual CLI consumes them.

    Plain owner-declared pads retain their existing schema. Generated KV proofs
    additionally bind the exact die and source bytes; external parameter changes
    require re-derivation into the inline, hashed bound netlist.
    """
    names = ('source_contract', 'static_head_unused_contract', 'pvw_padding_contract') + FUNC_OPENS_CONTRACTS
    present = [name for name in names if name in doc]
    if not present:
        return
    if 'source_contract' not in present:
        raise ValueError('derived pads require relay source_contract binding')
    digest = hashlib.sha256(Path(die_v).read_bytes()).hexdigest()
    if mparams:
        raise ValueError('derived pads do not bind external parameter overrides; re-derive inline netlist')
    sources = {}
    for name in present:
        contract = doc[name]
        if not isinstance(contract, dict) or contract.get('die_sha256') != digest:
            raise ValueError('derived pad contract die SHA mismatch: ' + name)
        if name == 'source_contract':
            if not contract.get('rtl') or not contract.get('rtl_sha256'):
                raise ValueError('derived relay pads missing source identity')
            rows = {contract['rtl']: contract['rtl_sha256'], **contract.get('forwarded_source_sha256', {})}
        else:
            rows = contract.get('source_sha256')
            if not isinstance(rows, dict) or not rows:
                raise ValueError('derived pad role missing source identity: ' + name)
        for rel, sha in rows.items():
            path = Path(root) / rel
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != sha:
                raise ValueError('derived pad contract source SHA mismatch: ' + rel)
            if rel in sources and sources[rel] != sha:
                raise ValueError('derived pad contracts disagree on source: ' + rel)
            sources[rel] = sha
    if idx is None:
        return
    _, _, _, insts = parse_die(str(die_v))
    # ROOT-BINDROLES 10-19 (owner: no ties/straps, no dangling functional ports): a KV-FUNC-OPENS role contract
    # admits UNREAD / OPEN OUTPUT bits of exact die instances only.  It can never excuse an input (a pad on an input
    # would turn a real tie-low into a pad bit), a master-wide entry, or an instance the die does not hold with that
    # master.  Ties, straps and unconnected inputs keep their own unchanged rules.
    if any(name in present for name in FUNC_OPENS_CONTRACTS):
        die_master = {inst: m for m, inst, *_ in insts}
        for mst, ent in (doc.get('pads') or {}).items():
            if isinstance(ent, dict) and 'KV-FUNC-OPENS' in str(ent.get('reason', '')):
                raise ValueError('KV-FUNC-OPENS role pads must be per instance, not master-wide: ' + mst)
        for inst, ent in doc.get('instances', {}).items():
            if not isinstance(ent, dict) or 'KV-FUNC-OPENS' not in str(ent.get('reason', '')):
                continue
            if die_master.get(inst) != ent.get('master'):
                raise ValueError(f'KV-FUNC-OPENS role pad names an instance/master not on the die: {inst}')
            mod = idx.get(ent['master'])
            # the provers EXTEND existing reviewed instance entries (source_contract / pvw_padding literal-zero input
            # permissions keep their own rule); an entry that only a KV-FUNC-OPENS contract originated is outputs-only
            prior = [s for s in re.split(r'\s*(?:\||;)\s*', str(ent.get('reason', '')))
                     if s.strip() and not s.strip().startswith('KV-FUNC-OPENS')]
            for pn in ent.get('ports', {}):
                d = mod.ports.get(pn, ('',))[0] if mod is not None else ''
                if d != 'output' and not (prior and d == 'input'):
                    raise ValueError(f'KV-FUNC-OPENS role pad on a non-output port: {inst}.{pn}')
    # The RTL index may prefer a caller-supplied file over the hashed repository
    # copy. Check the actual selected relay and its pinned descendants too.
    relay_masters = {m for m, *_ in insts
                     if re.fullmatch(r'qkd_(?:rlys|rlysh0?|landsh0?)_\d+|qkd_astk_rly_\d+_fl', m)}
    expected = {}
    for rel, sha in sources.items():
        if Path(rel).suffix not in ('.sv', '.v'):
            continue
        for module in parse_modules((Path(root) / rel).read_text(), str(Path(root) / rel)):
            expected[module.name] = sha
    seen = set()
    child_closure(idx, relay_masters, set(), seen)
    for master in relay_masters | seen:
        if master in expected:
            selected = idx.get(master)
            if selected is None or hashlib.sha256(Path(selected.path).read_bytes()).hexdigest() != expected[master]:
                raise ValueError('derived pads selected RTL differs from pinned source: ' + master)


def _spare_port(pads, mst, pn, inst, width, spare_out):
    """an open output port is spare when a pad declaration (instance entry first, then master) covers ALL its bits"""
    key = (mst, pn, inst) if (mst, pn, inst) in pads else (mst, pn)
    if key not in pads or width is None:
        return False
    if pad_bits(pads[key], width) >= set(range(width)):
        spare_out[mst] += width
        return True
    return False


def check(die_v, top, idx, amb, allow_model, mparams=None, max_list=40, straps=frozenset(), pads=None, reviewed_unread=None):
    """straps: {(master, port)} declared STRAP inputs (die constants by contract: tile ids, station indexes, group
    numbers); a constant on one of them is recorded as a strap, not as INPUT_TIED.  pads: {(master, port[, instance]): bit spec}
    declared PAD bits (load_pads): a constant 0 on a declared input bit is a pad bit, not INPUT_TIED; a tie to 1 / 'z, or
    on any undeclared bit, still fails.  Every other tied input fails."""
    pads = pads or {}
    nets, tin, tout, insts = parse_die(die_v, top)
    reviewed_unread = reviewed_unread or set()
    spare_drv = set()            # (net, bit) driven by a DECLARED spare output bit (pad declaration on an output port)
    spare_out = defaultdict(int)  # (master) -> declared spare output bits seen
    mparams = mparams or {}
    drv = defaultdict(int)       # (net) -> bitmask of driven bits (by count via lists below)
    drv_cnt = defaultdict(lambda: defaultdict(int))
    io_cnt = defaultdict(lambda: defaultdict(int))
    rd = defaultdict(set)
    for n in tin:
        w, lo = nets[n]
        for i in range(lo, lo + w):
            drv_cnt[n][i] += 1
    masters = {}
    findings = defaultdict(list)
    for mst, inst, params, cm in insts:
        if mst == '__assign__':
            findings['TOP_ASSIGN'].append(inst[:200])
            continue
        rec = masters.setdefault(mst, dict(instances=0, rtl=None, kind=None, param_sets={}, examples=[],
                                           die_port_not_in_rtl=set(), input_unconnected=set(), input_tied=set(),
                                           output_open=set(), width_mismatch={}, unparsed_conn=set(), straps=set(),
                                           duplicate_port=set(), pad_bits=defaultdict(int)))
        rec['instances'] += 1
        if len(rec['examples']) < 3:
            rec['examples'].append(inst)
        mod = idx.get(mst)
        if mod is None:
            rec['rtl'] = None
            continue
        rec['rtl'] = mod.path.replace(str(ROOT) + '/', '')
        rec['kind'] = 'model' if mst in allow_model else mod.kind(idx)
        rec['stub_reason'] = mod.stub_reason if rec['kind'] == 'stub' else None
        if not params and mst in mparams:     # sidecar: the master's hardened elaboration parameters
            params = {k: v for k, v in mparams[mst].items() if not k.startswith('_')}
        # inline #(...) overrides AND sidecar parameters must name a parameter of the RTL module (S81-LBGAP/G5 10-18:
        # only the sidecar was checked, so die.v's #(.HB(0)) on parameter-free masters reported params_not_in_rtl 0)
        unk = sorted(k for k in params if k not in mod.params)
        if unk:
            f_ = f'{mst}: {unk}'
            if f_ not in findings['PARAM_NOT_IN_RTL']:
                findings['PARAM_NOT_IN_RTL'].append(f_)
        pkey = json.dumps(params, sort_keys=True)
        if pkey not in rec['param_sets']:
            rec['param_sets'][pkey] = 0
        rec['param_sets'][pkey] += 1
        env = mod.env(params)
        rec['duplicate_port'].update(getattr(cm, 'dups', ()))
        for pn, ex in cm.items():
            if pn not in mod.ports:
                rec['die_port_not_in_rtl'].add(pn)
                continue
            d = mod.ports[pn][0]
            bits = expr_bits(ex, nets) if ex else []
            if bits is None:
                rec['unparsed_conn'].add(pn)
                continue
            if not bits:
                if d == 'input':
                    rec['input_unconnected'].add(pn)
                elif d == 'output' and not _spare_port(pads, mst, pn, inst, mod.width(pn, env), spare_out):
                    rec['output_open'].add(pn)
                continue
            w = mod.width(pn, env)
            if w is not None and w != len(bits):
                rec['width_mismatch'].setdefault(pn, set()).add((len(bits), w))
            pad_key = (mst, pn, inst) if (mst, pn, inst) in pads else (mst, pn)
            pset = pad_bits(pads[pad_key], w if w is not None else len(bits)) if pad_key in pads else set()
            for k_msb, b in enumerate(bits):
                if b[0] in ('CONST', 'Z'):
                    if d != 'output':
                        if b[0] == 'CONST' and (mst, pn) in straps:
                            rec['straps'].add(pn)
                        elif b[0] == 'CONST' and b[1] == 0 and (len(bits) - 1 - k_msb) in pset:
                            rec['pad_bits'][pn] += 1
                        else:
                            rec['input_tied'].add(pn)
                elif b[0] == 'UNDECL':
                    rec['unparsed_conn'].add(pn)
                elif d == 'output':
                    drv_cnt[b[0]][b[1]] += 1
                    if (len(bits) - 1 - k_msb) in pset:
                        spare_drv.add((b[0], b[1]))
                        spare_out[mst] += 1
                elif d == 'input':
                    rd[b[0]].add(b[1])
                else:                                   # inout (a bundled pass-through face, e.g. a PHY DFI bundle):
                    io_cnt[b[0]][b[1]] += 1             # drives a bit only where no output port drives it
                    rd[b[0]].add(b[1])
        for pn, (d, _) in mod.ports.items():
            if pn not in cm:
                if d == 'input':
                    rec['input_unconnected'].add(pn)
                elif d == 'output' and not _spare_port(pads, mst, pn, inst, mod.width(pn, env), spare_out):
                    rec['output_open'].add(pn)
    for n in tout:
        w, lo = nets[n]
        rd[n].update(range(lo, lo + w))
    for n, dc in io_cnt.items():
        for i, c in dc.items():
            if drv_cnt[n].get(i, 0) == 0:
                drv_cnt[n][i] += c
    for n, i in reviewed_unread:
        if i in rd.get(n, ()) or n in tin or (n, i) in spare_drv or drv_cnt.get(n, {}).get(i) != 1:
            raise ValueError('unread review REFUSED: permission is occupied/read, spare, or lacks exactly one driver; renewed semantic review required')
    undriven, multi, unread = defaultdict(int), defaultdict(int), defaultdict(int)
    for n, bs in rd.items():
        dc = drv_cnt.get(n, {})
        for i in bs:
            c = dc.get(i, 0)
            if c == 0:
                undriven[n] += 1
            elif c > 1:
                multi[n] += 1
    for n, dc in drv_cnt.items():
        for i, c in dc.items():
            if i not in rd.get(n, ()) and n not in tin and (n, i) not in spare_drv and (n, i) not in reviewed_unread:
                unread[n] += 1
            if c > 1 and i not in rd.get(n, ()):
                multi[n] += 1
    # ---------------- summary
    S = dict(masters=len(masters), instances=sum(r['instances'] for r in masters.values()),
             unbound_masters=0, stub_masters=0, ambiguous_masters=0, port_not_in_rtl=0, width_mismatch=0,
             input_unconnected=0, input_tied=0, unparsed_connections=0, duplicate_port_connections=0, undriven_net_bits=sum(undriven.values()),
             multi_driven_net_bits=sum(multi.values()), unread_net_bits=sum(unread.values()), output_open_ports=0, top_assigns=len(findings['TOP_ASSIGN']),
             params_not_in_rtl=len(findings['PARAM_NOT_IN_RTL']),
             strap_ports=sum(len(r['straps']) for r in masters.values()),
             pad_bits=sum(sum(r['pad_bits'].values()) for r in masters.values()),
             spare_out_bits=sum(spare_out.values()))
    out_m = {}
    for mst, r in sorted(masters.items()):
        bad = []
        if r['rtl'] is None:
            S['unbound_masters'] += 1; bad.append('UNBOUND')
        else:
            if r['kind'] == 'stub':
                S['stub_masters'] += 1; bad.append('STUB')
            if mst in amb:
                S['ambiguous_masters'] += 1; bad.append('AMBIGUOUS')
        for key, tag in (('die_port_not_in_rtl', 'PORT_NOT_IN_RTL'), ('width_mismatch', 'WIDTH_MISMATCH'),
                         ('input_unconnected', 'INPUT_UNCONNECTED'), ('output_open', 'OUTPUT_OPEN'), ('input_tied', 'INPUT_TIED'),
                         ('unparsed_conn', 'UNPARSED'), ('duplicate_port', 'DUPLICATE_PORT')):
            if r[key]:
                bad.append(tag)
                S[{'die_port_not_in_rtl': 'port_not_in_rtl', 'unparsed_conn': 'unparsed_connections',
                   'duplicate_port': 'duplicate_port_connections', 'output_open': 'output_open_ports'}.get(key, key)] += len(r[key])
        out_m[mst] = dict(verdict='PASS' if not bad else 'FAIL', fails=bad, instances=r['instances'], rtl=r['rtl'],
                          kind=r['kind'], stub_reason=r.get('stub_reason'), ambiguous_defs=amb.get(mst), examples=r['examples'],
                          param_sets=dict(list(r['param_sets'].items())[:8]),
                          die_port_not_in_rtl=sorted(r['die_port_not_in_rtl'])[:max_list],
                          input_unconnected=sorted(r['input_unconnected'])[:max_list],
                          input_tied=sorted(r['input_tied'])[:max_list],
                          straps=sorted(r['straps'])[:max_list],
                          pad_bits=dict(sorted(r['pad_bits'].items())[:max_list]),
                          output_open=sorted(r['output_open'])[:max_list],
                          width_mismatch={p: sorted(v) for p, v in sorted(r['width_mismatch'].items())[:max_list]},
                          unparsed_conn=sorted(r['unparsed_conn'])[:max_list],
                          duplicate_port=sorted(r['duplicate_port'])[:max_list])
    fail_keys = [k for k in S if k not in ('masters', 'instances', 'strap_ports', 'pad_bits', 'spare_out_bits') and S[k]]
    return dict(schema=SCHEMA, die_v=str(die_v), top=top, verdict='PASS' if not fail_keys else 'FAIL',
                failing=fail_keys, summary=S, masters=out_m,
                undriven_nets=dict(sorted(undriven.items(), key=lambda kv: -kv[1])[:200]),
                unread_nets=dict(sorted(unread.items(), key=lambda kv: -kv[1])[:200]),
                unread_classes=_classes(unread), undriven_classes=_classes(undriven), multi_driven_classes=_classes(multi),
                multi_driven_nets=dict(sorted(multi.items(), key=lambda kv: -kv[1])[:200]),
                top_assigns=findings['TOP_ASSIGN'][:20], params_not_in_rtl=findings['PARAM_NOT_IN_RTL'][:40])


_SV_KW = frozenset("""always always_comb always_ff always_latch and assert assign assume automatic begin bit buf bufif0 bufif1
byte case casex casez cover default defparam disable do else end endcase endfunction endgenerate endtask enum for force
forever function generate genvar if initial inout input int integer localparam logic module nand negedge nor not or output
parameter posedge property real reg repeat return signed string struct task typedef union unique unique0 unsigned var while
wire wor xnor xor priority final import export bind class virtual static const supply0 supply1 tri tri0 tri1 wand
""".split())


def _unlabel(body: str) -> str:
    """block labels removed: `begin : g_x` -> `begin ;`, `end : g_x` -> `end ;` (a statement boundary, so the instance
    after a generate label is seen at a boundary instead of being consumed with the label)"""
    return re.sub(r'\b(begin|end)\s*:\s*[A-Za-z_]\w*', r'\1 ;', body)


def instantiated(body: str):
    """module names instantiated in a (comment-stripped, preprocessed) module body: 'NAME [#(...)] INST [range] ('
    at a statement boundary; keywords are not module names.  Used to resolve the FULL child closure (Q-STUB 10-17:
    die_port_bind checked only the die-top masters, so 768 ROM-leaf children with no RTL in the run's source tree
    passed)."""
    # a generate-block label (`begin : g_x  child #(...) u (...)`) is dropped first (S81-LBGAP G6 10-18: the label was
    # read as the module name and the child after it was never seen -> missing from the child closure)
    masked = _unlabel(_lexical_mask(body, strings=True))
    out = set()
    for m in re.finditer(r'(?:^|;|\bbegin\b|\bend\b|\bendgenerate\b|\belse\b|\)|:)\s*([A-Za-z_]\w*)\s*', masked, re.M):
        name = m.group(1)
        if name in _SV_KW:
            continue
        i = m.end()
        if masked.startswith('#', i):
            j = masked.find('(', i)
            if j < 0 or masked[i + 1:j].strip():
                continue
            try:
                i = _closing_paren_masked(masked, j) + 1
            except ValueError:
                continue
        im = re.match(r'\s*([A-Za-z_]\w*|\\\S+)\s*(\[[^\]]*\]\s*)*\(', masked[i:])
        if not im or im.group(1) in _SV_KW:
            continue
        out.add(name)
    return out


def instance_param_overrides(body: str):
    """parameter overrides of the instances in a module body: [(master, inst, named [names], positional count)] for
    every 'NAME #(...) INST [range] (' at a statement boundary (same scan as instantiated()).  Named overrides are
    the depth-1 '.P(' tokens of the #(...) list; anything else at depth 1 counts as one positional value."""
    masked = _unlabel(_lexical_mask(body, strings=True))
    out = []
    for m in re.finditer(r'(?:^|;|\bbegin\b|\bend\b|\bendgenerate\b|\belse\b|\)|:)\s*([A-Za-z_]\w*)\s*', masked, re.M):
        name = m.group(1)
        i = m.end()
        if name in _SV_KW or not masked.startswith('#', i):
            continue
        j = masked.find('(', i)
        if j < 0 or masked[i + 1:j].strip():
            continue
        try:
            k = _closing_paren_masked(masked, j)
        except ValueError:
            continue
        im = re.match(r'\s*([A-Za-z_]\w*|\\\S+)\s*(\[[^\]]*\]\s*)*\(', masked[k + 1:])
        if not im or im.group(1) in _SV_KW:
            continue
        inner, depth, items, cur = masked[j + 1:k], 0, [], ''
        for ch in inner:
            if ch in '([{':
                depth += 1
            elif ch in ')]}':
                depth -= 1
            if ch == ',' and depth == 0:
                items.append(cur); cur = ''
            else:
                cur += ch
        items.append(cur)
        named, npos = [], 0
        for it in items:
            if not it.strip():
                continue
            nm = re.match(r'\s*\.\s*([A-Za-z_]\w*)\s*\(', it)
            if nm:
                named.append(nm.group(1))
            else:
                npos += 1
        out.append((name, im.group(1), named, npos))
    return out


def _kitparam_pick(cm, named):
    """DIE-HBM-97 11-09 (KITPARAM parity with bind.kit_closure, DIE-HBM-91 11-08): the chosen definition `cm` of a
    child does not declare named overrides `named` its instantiator sets.  -> (definition, None) when exactly one
    resolution exists among cm.alts (a preferred compatible definition: the highest rank; else every compatible
    definition has the same body), (None, reason) when compatible definitions differ and none is preferred (fails
    closed: the kit's own pick would be the first path), (None, None) when no other definition declares them."""
    ok = [d for d in getattr(cm, 'alts', []) if not Path(d.path).name.endswith('_bb.v')
          and set(named) <= set(d.params) and not (set(named) & getattr(d, 'localparams', set()))]
    if not ok:
        return None, None
    pr = [d for d in ok if d.pref_rank is not None]
    if pr:
        return max(pr, key=lambda d: d.pref_rank), None
    if len({_body_key(d) for d in ok}) == 1:
        return ok[0], None
    return None, f'{len(ok)} differing definitions declare them, none preferred: {sorted({d.path for d in ok})[:4]}'


def instance_param_errors(mod, idx, kitparam_out=None):
    """HEAD-92 11-09 (hd_lep0N l48hp1 GEN_LINT 'Can't find object for defparam COL0'): the die-top check compared only the
    die.v / sidecar overrides of the MASTERS with their RTL; an instance INSIDE a master (a generated wrapper's
    'core #(.COL0(2)) u_core') could name a parameter its RTL module does not declare, and the bind passed while every
    elaboration of that master fails.  Returns ['parent/inst -> child: reason [names]'] for named overrides that the child
    does not declare (or declares as localparam) and for more positional overrides than it has overridable parameters."""
    errs = []
    for c, inst, named, npos in instance_param_overrides(mod.body):
        cm = idx.get(c)
        if cm is None or Path(cm.path).name.endswith('_bb.v'):
            continue
        unk = sorted(set(p for p in named if p not in cm.params))
        if unk and kitparam_out is not None:
            # KITPARAM: the kit closure takes a definition that declares the instance's named parameters (the chosen
            # one is a stale preferred copy); the strict bind checks the same definition, and descends into it
            alt, why = _kitparam_pick(cm, set(named))
            if why:
                errs.append(f'{mod.name}/{inst} -> {c}: not declared {unk} in {cm.path}; {why}')
                continue
            if alt is not None:
                kitparam_out.append(dict(instance=f'{mod.name}/{inst}', child=c, params=unk, chosen=cm.path,
                                         used=alt.path, preferred=alt.pref_rank is not None, alt_file=alt.alt_file,
                                         module=alt))
                cm = alt
                unk = []
        lp = getattr(cm, 'localparams', set())
        loc = sorted(set(p for p in named if p in lp))
        if unk:
            errs.append(f'{mod.name}/{inst} -> {c}: not declared {unk}')
        if loc:
            errs.append(f'{mod.name}/{inst} -> {c}: localparam override {loc}')
        nover = len([p for p in cm.params if p not in lp])
        if npos > nover:
            errs.append(f'{mod.name}/{inst} -> {c}: {npos} positional overrides, {nover} parameters')
    return errs


def _is_trap(body, name):
    """`NAME u_trap ();` -- an elaboration trap: an undefined, port-less module instantiated inside a generate-if that
    only elaborates on an illegal parameter combination (ot_hdc_fp32_add_lat_CUTS_must_match_LAT); every instance of
    NAME in the body must have an empty port list"""
    insts = re.findall(r'\b' + re.escape(name) + r'\s+(?:#\s*\([^;]*?\)\s*)?[A-Za-z_]\w*\s*\(([^;]*?)\)\s*;', body)
    return bool(insts) and all(not x.strip() for x in insts)


def child_closure(idx, tops, allow_model, seen_out=None, traps_out=None, param_errs_out=None, kitparam_out=None):
    """walk every die master's RTL hierarchy: (unresolved {child: [parents]}, models {child: [parents]}, modules seen);
    seen_out (a set) receives the module names of the closure, traps_out (a dict) the elaboration traps {name: [parents]}
    (port-less undefined instances, _is_trap), which are not unresolved children; param_errs_out (a list) receives the
    instance-level parameter override errors of every module of the closure (instance_param_errors)"""
    unres, models, seen, todo = defaultdict(set), defaultdict(set), set(), sorted(t for t in tops if t in idx)
    if seen_out is not None:
        seen = seen_out
    alt_seen, prim_seen, kp = set(), set(), ([] if kitparam_out is None else kitparam_out)
    while todo:
        n = todo.pop()
        if isinstance(n, Module):              # a KITPARAM alternate definition: walked once per (name, file)
            mod, n = n, n.name
            if (n, mod.path) in alt_seen:
                continue
            alt_seen.add((n, mod.path))
        else:
            if n in prim_seen:
                continue
            prim_seen.add(n)
            mod = idx[n]
        seen.add(n)
        skip = set()
        if param_errs_out is not None:
            k0 = len(kp)
            param_errs_out.extend(instance_param_errors(mod, idx, kp))
            new = [r for r in kp[k0:] if r['module'] is not idx.get(r['child'])]
            todo += [r['module'] for r in new]
            # a child whose EVERY instance here took a KITPARAM alternate is not reached through its chosen definition
            masked = _unlabel(_lexical_mask(mod.body, strings=True))
            for c in {r['child'] for r in new}:
                ninst = len(re.findall(r'(?<![\w.$`])' + re.escape(c) + r'\s*(?:#\s*\(|[A-Za-z_\\])', masked))
                if ninst == sum(1 for r in new if r['child'] == c):
                    skip.add(c)
        for c in sorted(instantiated(mod.body) - {n}):
            if c not in idx:
                if _is_trap(mod.body, c):
                    if traps_out is not None:
                        traps_out.setdefault(c, set()).add(n)
                    continue
                unres[c].add(n)
                continue
            if c in allow_model or Path(idx[c].path).name.endswith('_bb.v'):
                models[c].add(n)
            if c not in prim_seen and c not in skip:
                todo.append(c)
    return ({k: sorted(v) for k, v in sorted(unres.items())}, {k: sorted(v) for k, v in sorted(models.items())},
            len(seen))


def _classes(d):
    """net-name classes (digits collapsed) -> bits, all nets (the per-net lists above are capped)"""
    c = defaultdict(lambda: [0, 0, None])
    for n, v in d.items():
        k = re.sub(r'\d+', 'N', n)
        c[k][0] += v; c[k][1] += 1; c[k][2] = c[k][2] or n
    return {k: dict(bits=v[0], nets=v[1], example=v[2]) for k, v in sorted(c.items(), key=lambda kv: -kv[1][0])}


def elab_kit(die_v, top, idx, mparams, out_dir, defines):
    """die top with every master's sidecar parameters inline + the RTL file closure (Verilator file list): a FULL-RTL
    elaboration of the die (no stubs: a master without RTL stays unresolved and fails the elaboration)."""
    out_dir = Path(out_dir).resolve(); out_dir.mkdir(parents=True, exist_ok=True)
    text = Path(die_v).read_text(errors='replace')
    used = set()

    def sub(m):
        mst, rest = m.group(2), m.group(3)
        used.add(mst)
        prm = {k: v for k, v in mparams.get(mst, {}).items() if not k.startswith('_')}
        if not prm or rest.lstrip().startswith('#'):
            return m.group(0)
        ps = ', '.join(f'.{k}({v})' for k, v in prm.items())
        return f'{m.group(1)}{mst} #({ps}){rest}'
    text = re.sub(r'^(\s+)(\w+)(\s+(?:#\s*\(.*?\)\s*)?[\w\\]\S*\s*\()', sub, text, flags=re.M)
    # Verilator's preprocessor stops at 40,000 tokens a line: break the long bit-concatenation lines at their commas
    text = '\n'.join(ln if len(ln) < 4000 else ln.replace(', ', ',\n      ') for ln in text.split('\n'))
    (out_dir / 'die_top.sv').write_text(text)
    files, seen, todo, missing = [], set(), sorted(used), []
    while todo:
        n = todo.pop()
        if n in seen:
            continue
        seen.add(n)
        mod = idx.get(n)
        if mod is None:
            missing.append(n); continue
        if mod.path not in files:
            files.append(mod.path)
        todo += sorted(mod.children(idx) - seen)
    incs = sorted({str(Path(f).parent) for f in files})
    fl = [f'+incdir+{d}' for d in incs] + [f'+define+{d}' for d in defines] + files + [str(out_dir / 'die_top.sv')]
    (out_dir / 'die_top.f').write_text('\n'.join(fl) + '\n')
    return dict(files=len(files), unresolved_modules=sorted(missing), top_file=str(out_dir / 'die_top.sv'),
                file_list=str(out_dir / 'die_top.f'))


def list_rtl_files(fl):
    """RTL files named by a file list or bench script: every token that is an existing *.sv / *.v path (relative to the
    repo root or to the list's directory); +define+ / +incdir+ / shell syntax ignored"""
    base, out = Path(fl).parent, []
    for tok in re.findall(r'[\w./+-]+\.s?v\b', strip_comments(Path(fl).read_text(errors='replace'))):
        if tok.startswith('+'):
            continue
        if tok.endswith('_bb.v'):
            continue
        for c in ((Path(tok),) if Path(tok).is_absolute() else (ROOT / tok, base / tok)):
            if c.is_file():
                s = str(c.resolve())
                if s not in out:
                    out.append(s)
                break
    return out


def ref_tile_sources(modules):
    """(source files, [spec paths]) of every hardened tile spec (physical/ref_tile/*/spec.json) whose top is in
    `modules` (sorted by spec path; a later spec wins a name conflict, recorded by rtl_index variants)"""
    out, used = [], []
    for sp in sorted((ROOT / 'physical/ref_tile').glob('*/spec.json')):
        try:
            sj = json.loads(sp.read_text())
        except Exception:
            continue
        if sj.get('top') not in modules:
            continue
        srcs = [str((ROOT / x).resolve()) for x in sj.get('sources', [])
                if isinstance(x, str) and (ROOT / x).is_file() and not x.endswith('_bb.v')]   # never a black box
        if srcs:
            used.append(str(sp.relative_to(ROOT)))
            out += [s for s in srcs if s not in out]
    return out, used


def _die_masters(die_v, top):
    try:
        _n, _ti, _to, insts = parse_die(die_v, top)
    except Exception:
        return set()
    return {i[0] for i in insts} - {'__assign__'}


def load_manifest(fl):
    """a file list / die RTL manifest -> (files, defines, libdirs): '+define+A+B' build defines, '+libdir+DIR' hard-macro
    model libraries (indexed, not preferred), other non-comment lines = RTL files (preferred over other definitions)"""
    base = Path(fl).parent
    files, defines, libdirs = [], [], []
    for ln in Path(fl).read_text().split('\n'):
        ln = ln.strip()
        if ln.startswith('+define+'):
            defines += [d for d in ln[len('+define+'):].split('+') if d]
        elif ln.startswith('+libdir+'):
            libdirs.append(ln[len('+libdir+'):])
        elif ln and not ln.startswith(('#', '//', '+', '-')):
            p = Path(ln)
            files.append(str(p if p.is_absolute() or (ROOT / p).exists() else base / p))
    return files, defines, libdirs


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('die_v')
    ap.add_argument('--top')
    ap.add_argument('--rtl-root', action='append', default=None, help='RTL tree(s) to index (default rtl/)')
    ap.add_argument('--rtl-file', action='append', default=[], help='extra RTL file (generated glue, PHY models ...)')
    ap.add_argument('-f', dest='filelists', action='append', default=[], help='file list (one path a line)')
    ap.add_argument('--define', action='append', default=[])
    ap.add_argument('--allow-model', action='append', default=[],
                    help='module allowed to be a behavioural model (hard analog / bit-array core); only meaningful as a '
                         'child: a die-level master named here is still reported as kind=model')
    ap.add_argument('--prefer', action='append', default=[], help='file whose definition wins over duplicates')
    ap.add_argument('--params', help='master parameter sidecar {"masters": {master: {param: value}}} '
                                      '(default: DIE_V.params.json when present; inline #(...) on an instance wins)')
    ap.add_argument('--elab-out', help='write DIR/die_top.sv (sidecar parameters inline) + DIR/die_top.f (RTL closure) '
                                       'for a full-RTL Verilator elaboration of the die')
    ap.add_argument('--closure', action='append', default=[], help='print the RTL file closure of MODULE (no die check)')
    ap.add_argument('--strap', action='append', default=[], help='MASTER:PORT declared strap input (a die constant by '
                    'contract, e.g. a tile id); a constant on it is recorded, not INPUT_TIED')
    ap.add_argument('--strap-file', help='JSON [[master, port], ...] or {"straps": [[master, port], ...]}')
    ap.add_argument('--pad-file', help='JSON {"pads": {master: {"reason": ..., "ports": {port: [[lo, hi], ...] | '
                    '{"logical_width": L}}}}}: declared DEDUPE padding bits (spare inputs tied low, spare outputs open); '
                    'or {"instances": {inst: {"master": master, "reason": ..., "ports": ...}}}; instance entries bind each logical width independently; default DIE_V.pads.json')
    ap.add_argument('--lib-root', action='append', default=[], help='hard-macro behavioural model tree indexed for the '
                    'child closure (e.g. physical/asap7_memory_macros)')
    ap.add_argument('--no-child-closure', action='store_true', help='check the die-top masters only (pre-Q-STUB behaviour)')
    ap.add_argument('--logic-free-stub', action='store_true',
                    help='HEAD-RTL-4: a master whose only behaviour is wiring assigns (no operator / always / child) is a STUB')
    ap.add_argument('--prefer-list', action='append', default=[], help='file list (or bench script) whose RTL files win '
                    'over other definitions of the same module (e.g. tools/s81_dv/frame_bench.f: the frames are built '
                    'from the _rne_* variants); its defines are NOT applied.  An earlier list wins; all below --prefer / -f / --rtl-file')
    ap.add_argument('--ref-tile-prefer', action='store_true', help='a hardened tile whose top is in the child closure '
                    'resolves its modules from its spec sources (physical/ref_tile/*/spec.json: the RTL of record of the '
                    'closed view); conflicting tiles are recorded (prefer_conflicts).  Below --prefer-list')
    ap.add_argument('--manifest-only', action='store_true',
                    help='HEAD-RTL-5: index ONLY the -f manifests / --rtl-file files (+ their +libdir+ and --lib-root '
                         'dirs): no default rtl/ + physical/**/rtl trees (they hold ref_tile / bind-bundle SNAPSHOT copies) '
                         'and no default macro dirs; every manifest entry must exist; a module of the closure defined '
                         'twice with different ports/parameters fails (ambiguous_children) even if a prefer rank picks one')
    ap.add_argument('--alt-file', action='append', default=[], help='DIE-HBM-97: RTL file indexed as an ALTERNATE '
                    'definition only (never the default pick, no prefer rank): used by the KITPARAM rule for an instance '
                    'whose named parameters the chosen definition lacks, or for a name defined nowhere else (the newer '
                    'leaf of a hard core whose RTL of record is newer than the as-built base)')
    ap.add_argument('--no-macro-dirs', action='store_true', help=f'do not index the memory macro libraries {MACRO_DIRS}')
    ap.add_argument('--unread-review', help='exact source-intent review JSON; default off')
    ap.add_argument('--unread-contract', help='exact reviewed source contract')
    ap.add_argument('--unread-manifest', help='immutable instance/range manifest approved separately by digest')
    ap.add_argument('--unread-manifest-sha256', help='explicit approved manifest SHA256; never inferred')
    ap.add_argument('--unread-proposal-out', help='write a proposal only; no admission or die verdict')
    ap.add_argument('--out')
    a = ap.parse_args(argv)
    global LOGIC_FREE_STUB
    LOGIC_FREE_STUB = a.logic_free_stub
    unread_args = (a.unread_review, a.unread_contract, a.unread_manifest, a.unread_manifest_sha256, a.unread_proposal_out)
    if any(unread_args):
        if not a.unread_review or not a.unread_contract or a.no_child_closure or a.closure:
            ap.error('unread mode requires review, contract and full child closure')
        if a.unread_proposal_out and (a.unread_manifest or a.unread_manifest_sha256):
            ap.error('proposal production and reviewed admission are separate operations')
        if not a.unread_proposal_out and not (a.unread_manifest and a.unread_manifest_sha256):
            ap.error('unread admission requires manifest and explicit approved SHA256')
    a.pad_file = a.pad_file or (a.die_v + '.pads.json' if Path(a.die_v + '.pads.json').exists() else None)
    pad_doc = json.loads(Path(a.pad_file).read_text()) if a.pad_file else {}
    pj = a.params or (a.die_v + '.params.json' if Path(a.die_v + '.params.json').exists() else None)
    mparams = json.loads(Path(pj).read_text()).get('masters', {}) if pj else {}
    try:
        validate_derived_pad_contracts(pad_doc, a.die_v, mparams)
    except (ValueError, OSError) as exc:
        ap.error(str(exc))
    pads = load_pads(pad_doc)
    straps = {tuple(s.split(':', 1)) for s in a.strap}
    if a.strap_file:
        sj = json.loads(Path(a.strap_file).read_text())
        straps |= {tuple(x) for x in (sj.get('straps', []) if isinstance(sj, dict) else sj)}
    if a.manifest_only and (a.rtl_root is not None or a.ref_tile_prefer or a.prefer_list):
        ap.error('--manifest-only: sources come from -f / --rtl-file only (no --rtl-root / --ref-tile-prefer / --prefer-list)')
    files = list(a.rtl_file)
    libdirs = []
    for fl in a.filelists:
        f_, d_, l_ = load_manifest(fl)
        files += f_; a.define += d_; libdirs += l_
    manifest_missing = sorted({f for f in files if not Path(f).is_file()}
                              | {d for d in libdirs if not ((ROOT / d) if not Path(d).is_absolute() else Path(d)).is_dir()})
    defines = {}
    for d in a.define:
        k, _, v = d.partition('=')
        defines[k] = v
    if a.manifest_only:
        roots = []
    else:
        roots = a.rtl_root if a.rtl_root is not None else (['rtl'] + sorted(str(p.relative_to(ROOT)) for p in (ROOT / 'physical').glob('**/rtl')
                                                                      if p.is_dir()))
    # S81-LBGAP G6 (10-18): memory macro models outside rtl/ (ot_sram_1r1w_256x256_m2_r2c2 ...) were not indexed unless
    # a caller listed each file; the macro libraries are indexed by default (macro-dir order wins for a macro name)
    roots = roots + libdirs + a.lib_root + ([d for d in MACRO_DIRS if (ROOT / d).is_dir()]
                                            if not (a.no_macro_dirs or a.manifest_only) else [])
    plist = []
    for L in reversed(a.prefer_list):           # rank: a later entry wins, so the FIRST --prefer-list is highest
        plist += [f for f in list_rtl_files(L) if f not in plist]
    files += [f for f in plist if f not in files]
    variants = {}
    idx, amb = rtl_index(roots, files, defines, plist + a.prefer + files, variants, a.alt_file)
    spec_used, prefer_conflicts = [], []
    if a.ref_tile_prefer and not a.closure:
        tops = _die_masters(a.die_v, a.top)
        seen0 = set()
        child_closure(idx, tops, set(a.allow_model), seen0)
        ssrc, spec_used = ref_tile_sources(seen0 | tops)
        files += [f for f in ssrc if f not in files]
        variants = {}
        idx, amb = rtl_index(roots, files, defines, ssrc + plist + a.prefer + files, variants, a.alt_file)
    if a.closure:
        seen, todo, files_ = set(), list(a.closure), []
        while todo:
            n = todo.pop()
            if n in seen or n not in idx:
                continue
            seen.add(n)
            if idx[n].path not in files_:
                files_.append(idx[n].path)
            todo += sorted(idx[n].children(idx) - seen)
        print('\n'.join(files_))
        return 0
    try:
        validate_derived_pad_contracts(pad_doc, a.die_v, mparams, idx)
    except (ValueError, OSError) as exc:
        ap.error(str(exc))
    reviewed_unread = None
    if any(unread_args):
        import die_bind_unread_manifest as um
        options = dict(defines=defines, allow_model=sorted(a.allow_model),
                       straps=sorted(straps), pads=sorted((list(k), v) for k, v in pads.items()))
        try:
            if a.unread_proposal_out:
                proposal = um.propose(a.unread_review, a.die_v, a.top, a.unread_contract,
                                      idx, mparams, options, ROOT, parse_die)
                Path(a.unread_proposal_out).write_text(json.dumps(proposal, indent=2, sort_keys=True) + '\n')
                print('UNREAD_PROPOSAL_ONLY sha256=' + um.digest(a.unread_proposal_out))
                return 0
            reviewed_unread = um.validate(a.unread_manifest, a.unread_manifest_sha256, a.unread_review,
                                          a.die_v, a.top, a.unread_contract, idx, mparams, options,
                                          ROOT, parse_die, expr_bits)
        except (ValueError, KeyError, OSError) as exc:
            ap.error(str(exc))
    try:
        rec = check(a.die_v, a.top, idx, amb, set(a.allow_model), mparams,
                    straps=frozenset(straps), pads=pads, reviewed_unread=reviewed_unread)
    except ValueError as exc:
        ap.error(str(exc))
    if reviewed_unread is not None:
        rec['reviewed_unread'] = dict(bits=len(reviewed_unread), manifest_sha256=a.unread_manifest_sha256,
                                      remaining_unread_bits=rec['summary']['unread_net_bits'])
    if not a.no_child_closure:
        # full RTL child closure (Q-STUB 10-17): every module instantiated anywhere under a die master must resolve
        cseen, traps, perrs, kitp = set(), {}, [], []
        unres, models, nmods = child_closure(idx, set(rec['masters']), set(a.allow_model), cseen, traps, perrs, kitp)
        # S81-LBGAP G6/G7 (10-18): a module of the closure defined more than once resolves by rule (--prefer / -f /
        # --rtl-file > --prefer-list > --ref-tile-prefer specs > macro dir > first); differing definitions are recorded,
        # and a FIRST pick among definitions with different PORTS or PARAMETERS (no rule names one) fails: it binds
        # whichever file sorted first (the 10-18 whole-die probe took base ot_v41_rom_elem_w10 -> PINNOTFOUND)
        var = {n: v for n, v in sorted(variants.items()) if n in cseen}
        # HEAD-RTL-5: in --manifest-only mode no rank may hide an interface conflict between two manifest entries
        amb_c = {n: v for n, v in var.items() if v['iface_differ'] and (v['by'] == 'first' or a.manifest_only)}
        rec['child_closure'] = dict(modules=nmods, unresolved_children=unres, model_children=models,
                                    variant_children=var, ambiguous_children=amb_c,
                                    elab_traps={k: sorted(v) for k, v in sorted(traps.items())},
                                    prefer_lists=a.prefer_list, ref_tile_specs_used=spec_used,
                                    instance_params_not_in_rtl=sorted(set(perrs))[:80],
                                    kitparam_resolved=[{k: v for k, v in r.items() if k != 'module'} for r in kitp],
                                    alt_files=a.alt_file)
        rec['summary']['unresolved_children'] = len(unres)
        rec['summary']['instance_params_not_in_rtl'] = len(set(perrs))
        rec['summary']['kitparam_resolved'] = len(kitp)
        if perrs:
            rec['verdict'] = 'FAIL'
            rec['failing'].append('instance_params_not_in_rtl')
            for e in sorted(set(perrs))[:20]:
                print(f"FAIL instance parameter {e}")
        rec['summary']['ambiguous_children'] = len(amb_c)
        rec['summary']['variant_children'] = len(var)
        if amb_c:
            rec['verdict'] = 'FAIL'
            rec['failing'].append('ambiguous_children')
            for c, v in amb_c.items():
                print(f"FAIL child {c} AMBIGUOUS: took {v['chosen']}, ports/parameters differ in {','.join(v['iface_differ'][:4])}")
        if unres:
            rec['verdict'] = 'FAIL'
            rec['failing'].append('unresolved_children')
            for c, ps in unres.items():
                print(f"FAIL child {c} (no RTL) instantiated in {','.join(ps[:6])}")
    rec['source_mode'] = 'manifest_only' if a.manifest_only else 'tree_index'
    rec['manifest_missing'] = manifest_missing
    if a.manifest_only:
        rec['summary']['manifest_missing'] = len(manifest_missing)
    if a.manifest_only and manifest_missing:
        rec['verdict'] = 'FAIL'
        rec['failing'].append('manifest_missing')
        for f in manifest_missing[:20]:
            print(f'FAIL manifest entry missing: {f}')
    rec['pads_declared'] = sorted(':'.join(k) for k in pads)
    rec['die_sha256'] = hashlib.sha256(Path(a.die_v).read_bytes()).hexdigest()
    rec['straps_declared'] = sorted(':'.join(s) for s in straps)
    rec['params_file'] = pj
    if a.elab_out:
        rec['elab'] = elab_kit(a.die_v, a.top, idx, mparams, a.elab_out, a.define)
        if rec['elab']['unresolved_modules']:
            rec['verdict'] = 'FAIL'
            rec['failing'].append('elab_unresolved_modules')
    rec['rtl_roots'] = roots; rec['rtl_files'] = files; rec['defines'] = a.define
    if a.out:
        Path(a.out).write_text(json.dumps(rec, indent=1) + '\n')
    S = rec['summary']
    for mst, r in rec['masters'].items():
        if r['verdict'] != 'PASS':
            det = []
            if r['die_port_not_in_rtl']:
                det.append('not_in_rtl=' + ','.join(r['die_port_not_in_rtl'][:8]))
            if r['width_mismatch']:
                det.append('width=' + ','.join(f'{p}:{v[0][0]}vs{v[0][1]}' for p, v in list(r['width_mismatch'].items())[:6]))
            if r['input_unconnected']:
                det.append('in_unconn=' + ','.join(r['input_unconnected'][:8]))
            if r['input_tied']:
                det.append('tied=' + ','.join(r['input_tied'][:8]))
            if r.get('duplicate_port'):
                det.append('dup=' + ','.join(r['duplicate_port'][:8]))
            print(f"FAIL {mst:34s} x{r['instances']:<6d} {'/'.join(r['fails'])} {' '.join(det)}")
    print('DIE_PORT_BIND ' + rec['verdict'] + ' ' + ' '.join(f'{k}={v}' for k, v in S.items()))
    return 0 if rec['verdict'] == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main())
