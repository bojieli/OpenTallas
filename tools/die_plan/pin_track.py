"""pin_track: PINTRACK (S81-OVFSTOP-10 12-19, COORD) -- a hard macro's M6 / M7 signal pins must sit on the routing track grid.

S81 kit c1x_t9 placed ot_s81sl_xrt1 at R0 y = 97.356 (plan origin_um + track_offset_um).  All 2114 of its M6 edge pins then lay
0.048 um off the M6 tracks (0.032 + 0.064 k um, read from the kit's 4_cts.odb), and detailed route died with
`[ERROR DRT-0255] Maze Route cannot find path` on 20 nets at those pins, after place + CTS + global route.  A sibling kit at
y = 69.276 was on track and routed.

The test, in die / type coordinates (W, H = LEF SIZE, cx, cy = the pin rect centre in the macro frame, DEF orientation O):
    x = ox + (W - cx if O in (MY, R180) else cx)        y = oy + (H - cy if O in (MX, R180) else cy)
(R90 / R270 / MXR90 / MYR90 as DEF defines them).  Every RECT of a non-POWER / GROUND pin on M6 (horizontal) must have
(y - offset) a multiple of the pitch, on M7 (vertical) (x - offset), within TOL_UM.  POLYGON pin shapes are not judged.

POLICY (COORD, #345 round 3 APPROVE): the plan gate protects a hard core only when it can read the core's LEF.  On the S81 plan of
record that is the 16 hard cores with M6 / M7 signal pins (ot_s81sl_xrt1 x14, ot_s81sl_xrt3 x2), and only in a tree that holds
their views; a core whose view it cannot read is WARN PINTRACK-UNJUDGED and never blocks.  The BLOCKING gate is the kit preflight
(macro_pin_track): it judges every placed macro against the kit's own LEFs and fails closed on anything it cannot read.

Two users, one test:
  plan_findings(raw, ...)   plan_gate_pre class PINTRACK: every partition_types[*].hard_cores[] entry with a lef, placed at
                            origin_um + track_offset_um (gen_phys.type_macros).  FAIL PINTRACK per off-grid core, naming the
                            layer, the offset and the track_offset_um that puts the pins on track.  Grid: die.layers of the plan,
                            else schema.ASAP7_LAYERS (M6 / M7 offset 0.032, pitch 0.064).  The module is MACRO <module> of
                            the LEF, else the LEF's only MACRO when its name or the LEF basename is <module> followed by
                            '_' / '.' / end (<module>_xoffN views).  A LEF not found (also via cores.resolve, as the kit generator
                            finds it) or without that MACRO is WARN PINTRACK-UNJUDGED per LEF / module with its core count
                            (review round 2, option i: the kit preflight is the fail-closed gate); LIST PINTRACK judged=
                            unjudged=, and LIST PINTRACK-LEF-SEARCH / -LEF-SOURCE record where the views were read from.
  kit_errors(kit, ...)      kit_preflight check macro_pin_track (blocking): every place_macro command of the kit's
                            MACRO_PLACEMENT_TCL (macro_place.tcl), options in any order, against the kit's own LEFs
                            (macros/*.lef + staged ADDITIONAL_LEFS) and the kit's make_tracks.tcl M6 / M7 tracks (else the
                            plan default above).  Instance -> master: the plan entry (kit_contract._plan_contents, with --plan /
                            --plan-dir), else the synthesized netlist run/results/asap7/*/base/1_2_yosys.v, else the kit RTL
                            (kit_contract._rtl_master_resolver).  Fail closed (review F1): a place_macro that is not a literal
                            static placement ([list ...], "$x ...", unknown option / orientation), a token count that differs
                            from the placements read, a MACRO_PLACEMENT_TCL the config names that is missing, an instance with
                            no master, or a master with no kit LEF is an error, never a silent pass.

    python3 tools/die_plan/pin_track.py plan PLAN.json [--tree T]       (rc 1 on a FAIL line)
    python3 tools/die_plan/pin_track.py kit KIT [--plan PLAN.json]      (rc 1 on an error)
"""
import glob
import os
import re
import sys
from collections import Counter
from pathlib import Path

CLASS = "PINTRACK"
AXIS = {"M6": "y", "M7": "x"}                       # M6 is horizontal: its tracks are y lines; M7 is vertical: x lines
DEFAULT_GRID = {"M6": (0.032, 0.064), "M7": (0.032, 0.064)}     # (offset, pitch) um: schema.ASAP7_LAYERS, stack13 4_cts.odb
TOL_UM = 1e-4


def lef_masters(text):
    """{master: (W, H, [(pin, layer, cx, cy)])}: the LEF SIZE and the centre of every M6 / M7 RECT of each non-POWER / GROUND pin"""
    out, cur, pin, layer, use, rects = {}, None, None, None, None, []
    for raw in text.splitlines():
        t = raw.replace(";", " ; ").split()
        if not t or t[0].startswith("#"):
            continue
        k = t[0]
        if k == "MACRO" and len(t) > 1:
            cur, pin = t[1], None
            out[cur] = [0.0, 0.0, []]
        elif cur is None:
            continue
        elif k == "SIZE" and pin is None and len(t) >= 4:
            out[cur][0], out[cur][1] = float(t[1]), float(t[3])
        elif k == "PIN" and len(t) > 1 and pin is None:
            pin, layer, use, rects = t[1], None, None, []
        elif k == "END" and len(t) > 1 and pin is not None and t[1] == pin:
            if use not in ("POWER", "GROUND"):
                out[cur][2].extend(rects)
            pin = None
        elif k == "END" and len(t) > 1 and t[1] == cur:
            cur, pin = None, None
        elif pin is not None and k == "USE" and len(t) > 1:
            use = t[1]
        elif pin is not None and k == "LAYER" and len(t) > 1:
            layer = t[1]
        elif pin is not None and k == "RECT" and layer in AXIS:
            v = [x for x in t[1:] if x != ";"]
            if v and v[0] == "MASK":
                v = v[2:]
            x0, y0, x1, y1 = (float(x) for x in v[:4])
            rects.append((pin, layer, (x0 + x1) / 2.0, (y0 + y1) / 2.0))
    return {m: (w, h, pins) for m, (w, h, pins) in out.items()}


def place_point(cx, cy, x, y, o, w, h):
    """macro-frame point -> die point for DEF orientation o at origin (x, y), LEF SIZE (w, h); kit_contract._place_rect's table"""
    f = {"R0": (cx, cy), "MX": (cx, h - cy), "MY": (w - cx, cy), "R180": (w - cx, h - cy), "R90": (h - cy, cx),
         "R270": (cy, w - cx), "MXR90": (cy, cx), "MYR90": (h - cy, w - cx)}
    if o not in f:
        raise ValueError(f"orientation {o}")
    a, b = f[o]
    return x + a, y + b


def residue(v, offset, pitch):
    """distance (um) of v above the track below it; 0.0 on a track (within TOL_UM)"""
    d = (v - offset) % pitch
    return 0.0 if d < TOL_UM or pitch - d < TOL_UM else round(d, 4)


def judge(spec, x, y, o, grid):
    """{layer: Counter(residue -> pins)} of the OFF-track M6 / M7 signal pins of master spec placed at (x, y) o, and the pin count"""
    w, h, pins = spec
    off, n = {}, 0
    for _pin, layer, cx, cy in pins:
        if layer not in grid:
            continue
        px, py = place_point(cx, cy, x, y, o, w, h)
        r = residue(py if AXIS[layer] == "y" else px, *grid[layer])
        n += 1
        if r:
            off.setdefault(layer, Counter())[r] += 1
    return off, n


def _fmt(v):
    return f"{round(v, 4):g}"


def axis_shift(spec, x, y, o, grid, layer):
    """(-r, pitch - r): the two smallest moves along the layer's axis that put every pin of that layer on track, or None when its
    pins sit at more than one phase (no translation fixes them at this orientation)"""
    w, h, pins = spec
    offset, pitch = grid[layer]
    phases = set()
    for _pin, ly, cx, cy in pins:
        if ly == layer:
            px, py = place_point(cx, cy, x, y, o, w, h)
            phases.add(residue(py if AXIS[layer] == "y" else px, offset, pitch))
    if len(phases) != 1:
        return None
    r = phases.pop()
    return -r, round(pitch - r, 4)


def describe(off, n, grid):
    """'<k> M6 signal pin(s) 0.048 um off the M6 track grid (0.032 + 0.064k um); ...' for judge()'s off counter"""
    parts = []
    for layer in sorted(off):
        o, p = grid[layer]
        rs = ", ".join(f"{_fmt(r)} um x{c}" for r, c in sorted(off[layer].items(), key=lambda t: (-t[1], t[0])))
        parts.append(f"{sum(off[layer].values())} of {n} M6/M7 signal pins on {layer} off the {layer} track grid "
                     f"({_fmt(o)} + {_fmt(p)}k um; offset {rs})")
    return "; ".join(parts)


# ---------------------------------------------------------------- plan gate (plan_gate_pre class PINTRACK)

def plan_grid(raw):
    """{layer: (offset, pitch)} of M6 / M7 from the plan's die.layers (schema.Plan.layers), else DEFAULT_GRID"""
    grid = dict(DEFAULT_GRID)
    die = (raw or {}).get("die")
    for L in (die.get("layers") or [] if isinstance(die, dict) else []):
        if isinstance(L, dict) and L.get("name") in AXIS and L.get("pitch_um"):
            grid[L["name"]] = (float(L.get("offset_um", 0.0)), float(L["pitch_um"]))
    return grid


ORIENTS = ("R0", "MX", "MY", "R180", "R90", "R270", "MXR90", "MYR90")


def _resolve(lef, bases, tree=None):
    """(LEF file, source) of a plan lef path: absolute, else under each named base ((label, dir) pairs); else as the kit generator
    finds it (cores.resolve: the die tree / $OT_REPO_ROOT, an absolute path re-rooted at its repository directory, the checkout's
    git object store).  (None, None) if absent.  source names where the view came from (recorded by the gate)."""
    p = Path(lef)
    if p.is_absolute() and p.is_file():
        return p, "absolute"
    if not p.is_absolute():
        for label, b in bases:
            if b and (Path(b) / lef).is_file():
                return Path(b) / lef, f"{label} {b}"
    try:
        import cores
        c = cores.resolve(lef, tree)
    except Exception:  # noqa: BLE001 -- no resolver: the LEF is reported unjudged, never passed
        return None, None
    if c is None or not Path(c).is_file():
        return None, None
    return Path(c), f"cores.resolve {os.environ.get('OT_REPO_ROOT') or tree or 'tool checkout'}"


_NAME_BOUNDARY = "_."             # after the module prefix: a variant suffix (_xoff8) or the file extension (.lef), or nothing


def named_after(name, mod):
    """True when name is mod, or mod followed by '_' or '.' (ot_hdc_v41x_attn_tr_x_xoff8, ot_s81sl_xrt1.lef): a bare prefix is not
    enough -- ot_s81sl_xrt1 is no prefix-name of ot_s81sl_xrt10, nor ot_hdc_v41x_attn_tr_x of ..._x16_bb / ..._xy (#366 review)"""
    return bool(mod) and name.startswith(mod) and (len(name) == len(mod) or name[len(mod)] in _NAME_BOUNDARY)


def master_of(masters, mod, lef=None):
    """(spec, why) of plan module mod in a LEF's {master: spec}: MACRO <mod>; else the LEF's only MACRO, but only when that MACRO's
    name or the LEF file's basename is named after mod (named_after: mod, then '_' / '.' / end) -- a view whose MACRO is named
    after its variant, e.g. ot_hdc_v41x_attn_tr_x -> MACRO ot_hdc_v41x_attn_tr_x_xoff8 (#345 review R3-F1: a renamed copy of
    another macro in a LEF of another name is NOT that module); (None, why) otherwise"""
    if mod in masters:
        return masters[mod], None
    if len(masters) == 1:
        only = next(iter(masters))
        base = Path(str(lef)).name if lef else ""
        if named_after(only, mod) or named_after(base, mod):
            return masters[only], None
        return None, f"has no MACRO {mod} (its only MACRO {only} is not named after it)"
    return None, f"has no MACRO {mod} ({len(masters)} MACROs)"


def plan_findings(raw, plan_path=None, tree=None, repo=None):
    """plan_gate_pre class PINTRACK:
      FAIL PINTRACK <type>: ...             BLOCKING: a hard core whose placed M6 / M7 signal pins are off track (names the fixing
                                            track_offset_um), or whose orientation is not one of the eight DEF orientations
      WARN PINTRACK-UNJUDGED <module>: ...  a hard-core LEF that is not found, or holds neither MACRO <module> nor exactly one MACRO:
                                            its cores are NOT judged (one line per LEF and module, with the core count and types).
                                            A WARN (PR #345 review round 2, option i): a core the plan gate cannot read is not known to
                                            carry M6 / M7 signal pins, and the kit preflight (macro_pin_track) judges every placed
                                            macro against the kit's own LEFs, fail closed.
      LIST PINTRACK judged=<n> unjudged=<m> one summary line
      LIST PINTRACK-LEF-SEARCH / PINTRACK-LEF-SOURCE   where the views were looked for, and where each one found came from
    The lef path is relative to the die tree root (the directory holding physical/die_plan): looked up under tree (--tree), repo
    ($OT_REPO), the plan's directory and its parents, then the way the kit generator resolves it (cores.resolve, $OT_REPO_ROOT)."""
    pp = Path(plan_path).resolve() if plan_path else None
    repo = repo or os.environ.get("OT_REPO")
    bases = [("--tree", tree), ("$OT_REPO", repo)] + ([("plan dir", d) for d in [pp.parent, *pp.parents]] if pp else [])
    grid, cache, found, out = plan_grid(raw), {}, {}, []
    unjudged, judged, sources = {}, 0, {}
    for tn, t in sorted(((raw or {}).get("partition_types") or {}).items()):
        if not isinstance(t, dict):
            continue
        for h in t.get("hard_cores") or []:
            if not isinstance(h, dict) or not h.get("lef") or not h.get("origin_um"):
                continue
            inst, mod, o = h.get("physical_inst") or h.get("inst"), h.get("module") or h.get("inst"), h.get("orient", "R0")
            lef = str(h["lef"])
            if lef not in found:
                found[lef] = _resolve(lef, bases, tree)
                if found[lef][1]:
                    sources.setdefault(found[lef][1], set()).add(lef)
            f = found[lef][0]
            if f is not None and f not in cache:
                cache[f] = lef_masters(f.read_text(errors="replace"))
            spec, why = master_of(cache[f], mod, lef) if f is not None else (None, "not found")
            if spec is None:
                u = unjudged.setdefault((mod, lef, why), [0, set()])
                u[0] += 1
                u[1].add(tn)
                continue
            if o not in ORIENTS:
                out.append(f"FAIL {CLASS} {tn}: hard core {inst} ({mod}) orientation {o!r} is not a DEF orientation: M6/M7 pin "
                           f"track grid NOT judged")
                continue
            judged += 1
            tx, ty = (list(h.get("track_offset_um") or [0.0, 0.0]) + [0.0, 0.0])[:2]
            x, y = h["origin_um"][0] + tx, h["origin_um"][1] + ty
            off, n = judge(spec, x, y, o, grid)
            if not off:
                continue
            fix, new = [], [tx, ty]
            for layer in sorted(off):
                k = 1 if AXIS[layer] == "y" else 0
                s = axis_shift(spec, x, y, o, grid, layer)
                if s is None:
                    fix.append(f"no track_offset_um[{k}] fixes {layer}: its pins sit at more than one phase at {o}")
                    continue
                a, b = round(new[k] + s[0], 4), round(new[k] + s[1], 4)
                new[k] = a if a >= -TOL_UM else b
                fix.append(f"track_offset_um[{k}] {_fmt([tx, ty][k])} -> {_fmt(new[k])}"
                           + (f" (or {_fmt(b)})" if new[k] == a else ""))
            out.append(f"FAIL {CLASS} {tn}: hard core {inst} ({mod} {o}) placed at ({_fmt(x)}, {_fmt(y)}) = origin_um "
                       f"[{_fmt(h['origin_um'][0])}, {_fmt(h['origin_um'][1])}] + track_offset_um [{_fmt(tx)}, {_fmt(ty)}]: "
                       f"{describe(off, n, grid)}; detailed route dies DRT-0255 at those pins; fix: {'; '.join(fix)}")
    for (mod, lef, why), (n, types) in sorted(unjudged.items()):
        ts = sorted(types)
        out.append(f"WARN {CLASS}-UNJUDGED {mod}: hard-core LEF {lef} {why} ({n} core(s) in {', '.join(ts[:4])}"
                   f"{' ...' if len(ts) > 4 else ''}): M6/M7 pin track grid NOT judged here (kit preflight macro_pin_track judges "
                   f"the placed macro); put the view in the gate tree (--tree / $OT_REPO / $OT_REPO_ROOT) or fix the plan lef path")
    n_un = sum(n for n, _t in unjudged.values())
    out.append(f"LIST {CLASS} judged={judged} unjudged={n_un} ({len(unjudged)} LEF/module pair(s) not read)")
    out.append(f"LIST {CLASS}-LEF-SEARCH --tree={tree or '-'} $OT_REPO={repo or '-'} plan_dir={pp.parent if pp else '-'} "
               f"(+ parents) cores.resolve $OT_REPO_ROOT={os.environ.get('OT_REPO_ROOT') or '-'}")
    for src, lefs in sorted(sources.items()):
        out.append(f"LIST {CLASS}-LEF-SOURCE {src}: {len(lefs)} LEF(s)")
    return out


# ---------------------------------------------------------------- kit preflight (kit_preflight check macro_pin_track)

def _norm(name):
    """a placed / netlist instance name in one plain form: no braces, no escaping backslash, no \\[ \\] escapes"""
    return name.strip().strip("{}").strip().lstrip("\\").replace("\\[", "[").replace("\\]", "]").replace("\\.", ".")


def _tcl_command(text, i):
    """[(word, literal)] of the Tcl command that starts at text[i], and the index after it.  A word is literal when it holds no
    $ / [ ] substitution ({braced} words always are).  The command ends at a newline or ';' (a backslash-newline continues it) or
    at the '}' that closes an enclosing block.  ValueError on an unbalanced brace / quote."""
    words, n = [], len(text)
    while i < n:
        c = text[i]
        if c in " \t\r":
            i += 1
        elif c == "\\" and i + 1 < n and text[i + 1] == "\n":
            i += 2
        elif c in "\n;}":
            break
        elif c == "{":
            depth, j = 1, i + 1
            while j < n and depth:
                if text[j] == "\\":
                    j += 2
                    continue
                depth += {"{": 1, "}": -1}.get(text[j], 0)
                j += 1
            if depth:
                raise ValueError("unbalanced {")
            words.append((text[i + 1:j - 1], True))
            i = j
        elif c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            if j >= n:
                raise ValueError('unbalanced "')
            words.append((text[i + 1:j], not re.search(r"[$\[]", text[i + 1:j])))
            i = j + 1
        else:
            j, depth, lit = i, 0, True
            while j < n and (depth or text[j] not in " \t\r\n;}"):
                if text[j] == "\\":
                    j += 2
                    continue
                if text[j] == "[":
                    depth, lit = depth + 1, False
                elif text[j] == "]" and depth:
                    depth -= 1
                elif text[j] == "$":
                    lit = False
                j += 1
            if j == i:                      # no progress: a terminator this reader does not end on -- refuse, never loop
                raise ValueError(f"unexpected {text[i]!r}")
            words.append((text[i:j], lit))
            i = j
    return words, i


_PM_TOKEN = re.compile(r"(?<![\w$:.-])place_macro(?![\w.-])")
_PM_VALUE_OPTS = ("-macro_name", "-location", "-orientation")
_NUMBER = re.compile(r"[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


def place_macros(text, name="macro_place.tcl"):
    """([(inst, x, y, orient)], [error]) of every place_macro command of a Tcl text, options in any order.  Fail closed: a
    place_macro token (outside a # comment line) that is not a literal static placement -- not at a command position, a
    non-literal -macro_name / -location / -orientation ([list ...], "$x ..."), a location that is not two numbers, an unknown
    option or orientation -- is an error, and so is any difference between the token count and the placements read."""
    code = "\n".join("" if ln.lstrip().startswith("#") else ln for ln in text.split("\n"))
    tokens = [m.start() for m in _PM_TOKEN.finditer(code)]
    placed, errors = [], []
    for pos in tokens:
        where = f"{name}:{code.count(chr(10), 0, pos) + 1}"
        prev = code[:pos].rstrip(" \t")
        if prev and prev[-1] not in "\n;{":
            errors.append(f"{where}: place_macro is not a command here (after {prev[-12:]!r}): not a static placement this check "
                          f"reads; M6/M7 pin track grid NOT checked")
            continue
        try:
            words, _end = _tcl_command(code, pos)
        except ValueError as e:
            errors.append(f"{where}: place_macro not parsable ({e}); M6/M7 pin track grid NOT checked")
            continue
        opts, k, bad = {}, 1, None
        while k < len(words) and bad is None:
            w, lit = words[k]
            if w == "-exact" and lit:
                k += 1
            elif w in _PM_VALUE_OPTS and lit and k + 1 < len(words):
                opts[w] = words[k + 1]
                k += 2
            else:
                bad = f"unexpected word {w!r}"
        mn, loc, ori = opts.get("-macro_name"), opts.get("-location"), opts.get("-orientation", ("R0", True))
        if bad is None:
            if mn is None or loc is None:
                bad = "no -macro_name" if mn is None else "no -location"
            elif not (mn[1] and loc[1] and ori[1]):
                bad = "a -macro_name / -location / -orientation value is not literal ($ or [ ] substitution)"
            elif len(loc[0].split()) != 2 or not all(_NUMBER.fullmatch(v) for v in loc[0].split()):
                bad = f"-location {{{loc[0]}}} is not two numbers"
            elif ori[0].strip() not in ORIENTS:
                bad = f"orientation {ori[0]!r} is not a DEF orientation"
        if bad is not None:
            errors.append(f"{where}: place_macro {bad}; M6/M7 pin track grid NOT checked")
            continue
        x, y = (float(v) for v in loc[0].split())
        placed.append((_norm(mn[0]), x, y, ori[0].strip()))
    if len(placed) != len(tokens) and not errors:
        errors.append(f"{name}: {len(tokens)} place_macro token(s) but {len(placed)} placement(s) read")
    return placed, errors


def kit_tracks(kit, cfg):
    """({layer: (offset, pitch)}, source) of M6 / M7: the kit's make_tracks file (MAKE_TRACKS, else make_tracks.tcl), else DEFAULT_GRID"""
    import kit_contract as KC
    f = KC._kfile(kit, cfg.get("MAKE_TRACKS", "") or "/") if cfg.get("MAKE_TRACKS") else Path(kit) / "make_tracks.tcl"
    grid = dict(DEFAULT_GRID)
    if f is None or not f.is_file():
        return grid, "default"
    seen = set()
    for line in f.read_text(errors="replace").splitlines():
        m = re.match(r"\s*make_tracks\s+(M\d+)\s+(.*)$", line)
        if not m or m.group(1) not in AXIS or m.group(1) in seen:
            continue
        a = AXIS[m.group(1)]
        o = re.search(rf"-{a}_offset\s+([-+\d.eE]+)", m.group(2))
        p = re.search(rf"-{a}_pitch\s+([-+\d.eE]+)", m.group(2))
        if o and p:
            grid[m.group(1)] = (float(o.group(1)), float(p.group(1)))
            seen.add(m.group(1))
    return grid, f.name


def netlist_masters(kit, masters):
    """{instance: master} from the synthesized netlist(s) run/results/asap7/*/base/1_2_yosys.v, cells of a kit LEF master only"""
    out = {}
    for v in sorted(glob.glob(os.path.join(str(kit), "run/results/asap7/*/base/1_2_yosys.v"))):
        with open(v, errors="replace") as fh:
            for line in fh:
                m = re.match(r"\s*([A-Za-z_][\w$]*)\s+(\\\S+|[A-Za-z_][\w$]*)\s*\(", line)
                if m and m.group(1) in masters:
                    out[_norm(m.group(2))] = m.group(1)
    return out


_OTHER_FORMS = re.compile(r"\bsetLocation\b|\bforeach\s+\{[^}]*\bmaster\b")


def kit_errors(kit, plan_dir=None, plan=None, info=None):
    """kit_preflight macro_pin_track: [error] for every placed macro with an off-track M6 / M7 signal pin, and, fail closed, for
    every placement it cannot read (place_macros), a MACRO_PLACEMENT_TCL the config names that is missing, and every placed macro
    whose master or master LEF cannot be found.  info (dict): what was measured; info['not_read'] names placements in other forms
    (odb setLocation / foreach master lists) this check does not read."""
    import kit_contract as KC
    kit = Path(kit)
    info = {} if info is None else info
    cfg = KC._mk(kit)
    named = cfg.get("MACRO_PLACEMENT_TCL")
    mp = KC._kfile(kit, named) if named else kit / "macro_place.tcl"
    if named and (mp is None or not mp.is_file()):
        info.update(applies=True, reason="MACRO_PLACEMENT_TCL missing")
        return [f"MACRO_PLACEMENT_TCL {named} is not a file in the kit: macro placement and M6/M7 pin track grid NOT checked"]
    if mp is None or not mp.is_file():
        info.update(applies=False, reason="no MACRO_PLACEMENT_TCL and no macro_place.tcl: no static macro placement")
        return []
    text = mp.read_text(errors="replace")
    placed, errors = place_macros(text, mp.name)
    if _OTHER_FORMS.search(text):
        info["not_read"] = f"{mp.name} also places macros by setLocation / foreach master lists: those are not judged here"
    if not placed and not errors:
        info.update(applies=False, reason=f"{mp.name}: no place_macro command")
        return []
    files = sorted((kit / "macros").glob("*.lef")) if (kit / "macros").is_dir() else []
    for w in cfg.get("ADDITIONAL_LEFS", "").split():
        f = KC._kfile(kit, w)
        if f is not None and f.is_file() and f not in files:
            files.append(f)
    masters = {}
    for f in files:
        masters.update(lef_masters(f.read_text(errors="replace")))
    grid, src = kit_tracks(kit, cfg)
    by_plan = {}
    if not (plan or plan_dir) and (kit / "kit_plan.json").is_file():
        # run_kit.sh runs the kit's own kit_preflight.py with no --plan / --plan-dir (S81 gutter kits, 12-19: 1 / 44 macros 'master not found' although the kit carries the
        # plan it was generated from): feed that plan.  Only when the caller names none; the rest of the check is unchanged (an unresolved master still fails closed)
        plan = kit / "kit_plan.json"
        info["plan_from"] = "kit_plan.json"
    if plan or plan_dir:
        by_plan = {_norm(k): (v.get("module") or v.get("inst")) for k, v in
                   (KC._plan_contents(kit, KC._MacroPlan(kit, plan or plan_dir, directory=not plan)) or {}).items()}
    by_net, by_rtl = None, None
    sizes = {m: (w, h) for m, (w, h, _p) in masters.items()}
    n_pins, how = 0, Counter()
    untrusted = info.get("plan_from") == "kit_plan.json"        # the plan came from the kit's own file, not from the caller: an unauthenticated input to a fail-closed gate
    for inst, x, y, o in placed:
        master, why = by_plan.get(inst), None
        if untrusted and master and master in masters:
            # PINTRACK hardening (reviewer of #374): a hand-written kit_plan.json mapping an off-track instance to a LEF without M6 / M7 pins must not turn the gate off.  The
            # synthesized netlist, then the kit RTL, decide first; the kit plan only names a master they cannot resolve, and a master they DO resolve that the plan contradicts is an error
            by_net = netlist_masters(kit, masters) if by_net is None else by_net
            ext = by_net.get(inst)
            if not ext:
                by_rtl = by_rtl or KC._rtl_master_resolver(kit)
                ext = by_rtl(inst, sizes)[0]
            if ext and ext != master:
                errors.append(f"{inst} at ({_fmt(x)}, {_fmt(y)}) {o}: kit_plan.json names master {master} but the {'netlist' if by_net.get(inst) else 'kit RTL'} says {ext}: "
                              f"the kit's own plan copy is not trusted over them; M6/M7 pin track grid NOT checked")
                how["plan-disagrees"] += 1
                continue
            how["netlist" if by_net.get(inst) else "rtl" if ext else "plan"] += 1
        elif master and master in masters:
            how["plan"] += 1
        else:                               # no plan entry, or its module is no kit LEF MACRO: the netlist / RTL name the real master
            plan_master = master
            by_net = netlist_masters(kit, masters) if by_net is None else by_net
            master = by_net.get(inst)
            if master:
                how["netlist"] += 1
            else:
                by_rtl = by_rtl or KC._rtl_master_resolver(kit)
                master, why = by_rtl(inst, sizes)
                how["rtl" if master else "unresolved"] += 1
            if not master and plan_master:          # keep the plan's name for the fail-closed message below
                master = plan_master
        if not master:
            errors.append(f"{inst} at ({_fmt(x)}, {_fmt(y)}) {o}: master not found (no plan entry, no synthesized netlist cell, "
                          f"kit RTL: {why}): M6/M7 pin track grid NOT checked")
            continue
        if master not in masters:
            errors.append(f"{inst} ({master}) at ({_fmt(x)}, {_fmt(y)}) {o}: no LEF of master {master} in the kit (macros/*.lef, "
                          f"ADDITIONAL_LEFS): M6/M7 pin track grid NOT checked")
            continue
        off, n = judge(masters[master], x, y, o, grid)
        n_pins += n
        if off:
            moves = []
            for layer in sorted(off):
                s = axis_shift(masters[master], x, y, o, grid, layer)
                a = AXIS[layer]
                v = y if a == "y" else x
                moves.append(f"{layer}: no single {a} move puts them all on track at {o}" if s is None else
                             f"move {a} {_fmt(v)} -> {_fmt(v + s[0])} or {_fmt(v + s[1])} (the plan track_offset_um)")
            errors.append(f"{inst} ({master} {o}) at ({_fmt(x)}, {_fmt(y)}): {describe(off, n, grid)} [tracks: {src}]; "
                          f"detailed route dies DRT-0255 at those pins; {'; '.join(moves)}")
    info.update(applies=True, macros=len(placed), m6_m7_pins=n_pins, tracks=src, masters_from=dict(how))
    return errors


def main(argv=None):
    import argparse
    import json
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("plan")
    p.add_argument("--tree")
    k = sub.add_parser("kit")
    k.add_argument("kit")
    k.add_argument("--plan")
    k.add_argument("--plan-dir")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    if a.cmd == "plan":
        lines = plan_findings(json.loads(Path(a.plan).read_text()), a.plan, a.tree)
        print("\n".join(lines) or f"PASS {CLASS}")
        return int(any(x.startswith("FAIL") for x in lines))
    info = {}
    errs = kit_errors(a.kit, a.plan_dir, a.plan, info)
    print("\n".join(errs) or "PASS macro_pin_track", json.dumps(info), sep="\n")
    return int(bool(errs))


if __name__ == "__main__":
    sys.exit(main())
