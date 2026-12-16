#!/usr/bin/env python3
"""kv_static_precheck.py -- static, pre-run checks for the KV / pv kit failure classes found 2026-12-13.

Every check reads files of ONE kit directory (nothing is run, no database is opened) and fails closed: an unreadable
input is a FAIL, a check that does not apply says NA with the reason.  Each function returns (errors, info) with the
same shape as tools/die_plan/kit_contract.py checks, so one line in kit_contract.CHECKS / run_all can adopt it.

  stations   stacked boundary stations and stations inside landing rectangles           (istations.tcl, landing_placement.tcl)
             class: kv3_pv_v1e (3 stations on (64.8, 241.92)), v2ne (2 on (980.64, 609.12)), v4n (station inside 14
             cland rects) -> GRT overflow 22k-50k that no density setting repairs.
             ADVISORY by default (measured: kv3_pv_v1 routes with 11 triple stacks, so geometry alone does not predict
             overflow); --fail-depth N / --fail-inside make it a gate for one unit.  Warnings list every stack.
  latch      dly_latch_sites.tsv names vs the synthesised netlist            (dly_latch_sites.tsv, 1_synth_odb.v)
             class: kv3_pv_v6 died 3 times in 3_5: table said `.q$_DFF_P_`, netlist has `.r[0]$_DFF_P_` (406/406 flop
             names absent), then the unescaped bracket (odb stores `r\\[0\\]`).  Checks latch + launch + capture names
             exist as netlist instances, and that bracketed names use the odb-escaped spelling.
  die-area   config.mk DIE_AREA / CORE_AREA vs the plan outline                     (config.mk, freeze.json, --plan-outline)
             class: hub_C / sys_c kit 2160 wide vs plan 4320; S81 q6c outline.
  mem        declared container memory vs measured step peak                        (--step, --mem, DIE_AREA)
             class: hg_v1p2 3_5 killed at the 16 GB cap (measured 16.77 GB), v1n GRT 91 GB peak.
  tap-groups OT_TAP_GROUP_RE / OT_TAP_GROUP_FIXED vs netlist sequential cell names      (config.mk, 1_synth_odb.v)
             same rule as clock_taps.tcl (unanchored regexp per sink instance name, capture 1 = key; every FIXED key must
             own >= 1 sink).  class: kv3_pv_v6 CTS stop, regex tail `_sg0[/.]q` vs netlist `_sg0.r[0]$_DFF_P_` -> 0 groups.
  hooks      config.mk assignments that REPLACE an earlier *_TCL / *_SDC hook without chaining it
             class: S81 col line 45 PRE_DETAIL_PLACE_TCL = pre_dp_hotblk.tcl wiped by `override` on line 179 (blockage
             never removed -> detail place and route failures).  Chain files (`source x.tcl`) are followed.

  kv_static_precheck.py all KIT [--step 3_5|5_1_grt|5_2_route --mem GB] [--plan-outline WxH] [--netlist F] [--json OUT]
  kv_static_precheck.py {stations|latch|die-area|mem|hooks} KIT ...
Lane call order: RIGHT AFTER SYNTH (netlist 1_synth_odb.v exists) run `all KIT --step ... --mem ...`: latch and tap-groups
need the netlist; stations / die-area / hooks / mem can run earlier, at kit generation.
Exit 0 = no FAIL (WARN allowed), 1 = FAIL.  Pre-launch use: run `all` right after kit generation (before synth for
stations/die-area/hooks/mem; after synth for latch) and again before any resume that changes the declared memory.
"""
import argparse
import collections
import json
import math
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------- measured step peaks (extend; never guess)
# (step, die width um, die height um, peak GB, source).  A peak from a killed run is a LOWER bound.
MEASURED_PEAKS = [
    ("3_5", 3818.88, 1520.64, 16.77, "hg_v3 probe kit 3_5 'Peak memory: 16765936KB' (diag_kv_area.md, epyc8 19:43)"),
    ("5_1_grt", 4320.0, 1520.64, 91.25, "kv3_pv_v1n GRT Error 247 'Peak memory: 91252820KB' (killed: lower bound)"),
    ("5_1_grt", 3818.88, 1520.64, 53.39, "kv3_hg_v1p4 GRT Error 247 'Peak memory: 53393832KB' (killed: lower bound)"),
    ("5_2_route", 3818.88, 1520.64, 89.6, "hg_v1p5 detailed route peak 89.6 GB (diag_kv_area.md)"),
]
MEM_MARGIN = 1.10       # headroom over the area-scaled measurement
STEP_ALIASES = {"3_5_place_dp": "3_5", "do-3_5_place_dp": "3_5", "grt": "5_1_grt", "do-5_1_grt": "5_1_grt",
                "route": "5_2_route", "drt": "5_2_route", "do-5_2_route": "5_2_route"}

TOL_UM = 0.005


# ---------------------------------------------------------------- shared parsing
def read_text(path):
    return Path(path).read_text(errors="replace")


def tcl_words(line):
    """Split one Tcl command line into words; {braced} words are kept whole (braces stripped), backslashes kept."""
    words, i, n = [], 0, len(line)
    while i < n:
        c = line[i]
        if c.isspace():
            i += 1
        elif c == "{":
            depth, j = 1, i + 1
            while j < n and depth:
                if line[j] == "\\":
                    j += 2
                    continue
                depth += line[j] == "{"
                depth -= line[j] == "}"
                j += 1
            words.append(line[i + 1:j - 1])
            i = j
        else:
            j = i
            while j < n and not line[j].isspace():
                j += 1
            words.append(line[i:j])
            i = j
    return words


def parse_config_mk(text):
    """-> list of dict(line, var, op, override, value) in file order (continuations joined, comments dropped)."""
    rows, buf, start = [], "", 0
    for no, raw in enumerate(text.splitlines(), 1):
        if not buf:
            start = no
        line = raw.rstrip()
        if line.endswith("\\"):
            buf += line[:-1] + " "
            continue
        buf += line
        stmt, buf = buf, ""
        if stmt.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s*(override\s+)?(?:export\s+)?(override\s+)?([A-Za-z_]\w*)\s*(\?=|:=|::=|\+=|=)\s*(.*?)\s*$", stmt)
        if m:
            rows.append(dict(line=start, var=m.group(3), op=m.group(4), override=bool(m.group(1) or m.group(2)),
                             value=m.group(5)))
    return rows


def effective(rows):
    """var -> dict(value, line, history[]) with GNU make precedence: `?=` keeps an earlier value, an `override`
    assignment cannot be replaced by a later ordinary one, otherwise the last assignment wins.  `+=` is not a
    replacement and is ignored here."""
    eff = {}
    for r in rows:
        v = r["var"]
        if r["op"] == "+=":
            continue
        cur = eff.get(v)
        if cur is None:
            eff[v] = dict(value=r["value"], line=r["line"], override=r["override"], history=[(r["line"], r["value"])])
            continue
        if r["op"] == "?=":
            continue
        if cur["override"] and not r["override"]:
            continue
        cur["history"].append((r["line"], r["value"]))
        cur.update(value=r["value"], line=r["line"], override=r["override"])
    return eff


def _num_list(value):
    try:
        return [float(t) for t in value.split()]
    except ValueError:
        return None


def die_dims(kit):
    cfg = effective(parse_config_mk(read_text(Path(kit) / "config.mk")))
    v = _num_list(cfg["DIE_AREA"]["value"]) if "DIE_AREA" in cfg else None
    if not v or len(v) != 4:
        return None
    return v[2] - v[0], v[3] - v[1]


# ---------------------------------------------------------------- stations
_PLACE = ("is_place", "is_place_alt")


def parse_stations(text):
    """istations.tcl -> [(pattern, x, y, tag, line)] for is_place / is_place_alt calls."""
    out = []
    for no, line in enumerate(text.splitlines(), 1):
        if not line.startswith(_PLACE):
            continue
        w = tcl_words(line)
        try:
            if w[0] == "is_place" and len(w) >= 5:
                pat, x, y, tag = w[1], float(w[2]), float(w[3]), w[4]
            elif w[0] == "is_place_alt" and len(w) >= 7:
                pat, x, y, tag = w[1], float(w[4]), float(w[5]), w[6]
            else:
                continue
        except ValueError:
            continue
        out.append((pat, x, y, tag, no))
    return out


_RECT = re.compile(r"\{\s*(u_cland_\S+)\s+\{\s*([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s*\}\s+(\S+?)\s*\}")


def parse_landing_rects(text):
    """landing_placement.tcl -> [(name, x0, y0, x1, y1, tag)] of every {name {x0 y0 x1 y1} tag} group entry."""
    return [(m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5)), m.group(6))
            for m in _RECT.finditer(text)]


def stations(kit, fail_depth=None, fail_inside=False):
    """ADVISORY by default.  Measured 12-13 on real kits: stack depth and inside-rect counts do NOT separate failing from
    routing units (kv3_pv_v1 routed with 11 triple stacks and 2 inside-rect stations; v1e, which overflowed, has one
    triple stack and none inside), so a hard FAIL on geometry alone would block good kits.  fail_depth=N / fail_inside
    turn the rows into errors for a lane that wants them as a gate on a specific unit."""
    kit = Path(kit)
    ist = kit / "istations.tcl"
    if not ist.is_file():
        return [], dict(applies=False, reason="no istations.tcl")
    st = parse_stations(read_text(ist))
    if not st:
        return ["istations.tcl has no is_place rows (generator output changed?)"], dict(applies=True, stations=0)
    err, warn = [], []
    by_pt = {}
    for pat, x, y, tag, no in st:
        by_pt.setdefault((round(x / TOL_UM), round(y / TOL_UM)), {})[pat] = (x, y, no)
    deepest, stacked = 0, collections.Counter()
    for key, pats in sorted(by_pt.items(), key=lambda kv: -len(kv[1])):
        d = len(pats)
        deepest = max(deepest, d)
        if d < 2:
            break
        stacked[d] += 1
        x, y, _ = next(iter(pats.values()))
        msg = "%d stations on (%g, %g): lines %s" % (d, x, y, ",".join(str(v[2]) for v in pats.values()))
        (err if fail_depth and d >= fail_depth else warn).append(msg)
    inside = []
    lp = kit / "landing_placement.tcl"
    rects = parse_landing_rects(read_text(lp)) if lp.is_file() else []
    for pat, x, y, tag, no in st:
        for name, x0, y0, x1, y1, rtag in rects:
            if x0 - TOL_UM <= x <= x1 + TOL_UM and y0 - TOL_UM <= y <= y1 + TOL_UM:
                inside.append("station %s (line %d) at (%g, %g) inside landing rect %s" % (pat, no, x, y, name))
                break
    (err if fail_inside else warn).extend(inside)
    return err, dict(applies=True, stations=len(st), points=len(by_pt), deepest_stack=deepest,
                     stacks_by_depth=dict(stacked), landing_rects=len(rects), inside_landing=len(inside),
                     warnings=warn[:40], advisory=not (fail_depth or fail_inside))


# ---------------------------------------------------------------- latch table
def odb_name(n):
    """Spelling the odb stores/looks up: brackets escaped with a backslash."""
    return re.sub(r"(?<!\\)([\[\]])", r"\\\1", n)


def plain_name(n):
    return n.replace("\\", "")


def parse_latch_table(text):
    rows = []
    for no, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        f = line.split("\t")
        rows.append((no, f))
    return rows


_INST_LINE = re.compile(r"^\s*[A-Za-z_]\w*\s+(\\\S+|[A-Za-z_][\w$.]*)\s*\(")


def netlist_has(netlist, wanted):
    """Stream a structural netlist; -> set of the wanted plain names that occur as instance names."""
    found = set()
    left = set(wanted)
    with open(netlist, errors="replace") as fh:
        for line in fh:
            m = _INST_LINE.match(line)
            if not m:
                continue
            n = plain_name(m.group(1)).strip()
            if n in left:
                found.add(n)
                left.discard(n)
                if not left:
                    break
    return found


def _near(name, pool_prefixes):
    """Cheap hint: another instance sharing the prefix up to the last '.' (what the netlist calls the flop)."""
    pre = name.rsplit(".", 1)[0] + "."
    return sorted(p for p in pool_prefixes.get(pre, ()))[:3]


_FLOP_SPELL = re.compile(r"^(.*_sg[0-9]+)\.(?:q|r\[0\])(\$_DFF_P_)$")


def _flop_alts(n):
    m = _FLOP_SPELL.match(n)
    return [x for x in (m[1] + ".q" + m[2], m[1] + ".r[0]" + m[2]) if x != n] if m else []


def latch(kit, netlist=None, cols=(0, 2, 3), bracket_odb=True):
    kit = Path(kit)
    tbl = kit / "dly_latch_sites.tsv"
    if not tbl.is_file():
        return [], dict(applies=False, reason="no dly_latch_sites.tsv")
    net = Path(netlist) if netlist else kit / "1_synth_odb.v"
    if not net.is_file():
        return ["netlist %s missing: run after synthesis (the table cannot be judged without it)" % net], dict(applies=True)
    rows = parse_latch_table(read_text(tbl))
    if not rows:
        return ["dly_latch_sites.tsv is empty"], dict(applies=True, rows=0)
    err, want = [], {}
    for no, f in rows:
        if len(f) != 8:
            err.append("line %d: %d fields, 8 expected" % (no, len(f)))
            continue
        for c in cols:
            want.setdefault(plain_name(f[c]), []).append((no, c + 1, f[c]))
    # DLY-SITE-SPELL: dly_latch_sites.tcl resolve() maps a dly_keep flop name to its other spelling (.q / .r[0]); judge the same way
    alts = {n: _flop_alts(n) for n in want}
    probe = set(want)
    for a in alts.values():
        probe.update(a)
    found = netlist_has(net, probe)
    absent = []
    for n in want:
        if n in found:
            continue
        hit = [a for a in alts[n] if a in found]
        if len(hit) == 1:
            continue
        if len(hit) > 1:
            err.append("line %d col %d: %s resolves to two instances (%s)" % (want[n][0][0], want[n][0][1], want[n][0][2], " and ".join(hit)))
        absent.append(n)
    for n in absent[:20]:
        no, col, raw = want[n][0]
        err.append("line %d col %d: %s is not an instance of %s" % (no, col, raw, net.name))
    if len(absent) > 20:
        err.append("... %d absent names in total" % len(absent))
    if bracket_odb:
        bad = [(no, col, raw) for lst in want.values() for no, col, raw in lst if raw != odb_name(raw)]
        for no, col, raw in bad[:10]:
            err.append("line %d col %d: %s has unescaped brackets (odb spelling is %s)" % (no, col, raw, odb_name(raw)))
        if len(bad) > 10:
            err.append("... %d unescaped names in total" % len(bad))
    return err, dict(applies=True, rows=len(rows), names=len(want), absent=len(absent))


# ---------------------------------------------------------------- die area vs plan
def parse_outline(s):
    m = re.fullmatch(r"\s*([\d.]+)\s*[x,X]\s*([\d.]+)\s*", s)
    if not m:
        raise ValueError("outline must be WxH in um, got %r" % s)
    return float(m.group(1)), float(m.group(2))


def die_area(kit, plan_outline=None):
    kit = Path(kit)
    if not (kit / "config.mk").is_file():
        return ["config.mk missing"], dict(applies=True)
    cfg = effective(parse_config_mk(read_text(kit / "config.mk")))
    die = _num_list(cfg["DIE_AREA"]["value"]) if "DIE_AREA" in cfg else None
    if not die or len(die) != 4:
        return ["config.mk has no numeric DIE_AREA"], dict(applies=True)
    w, h = die[2] - die[0], die[3] - die[1]
    err, info = [], dict(applies=True, die=[w, h])
    core = _num_list(cfg["CORE_AREA"]["value"]) if "CORE_AREA" in cfg else None
    if core and len(core) == 4:
        if core[0] < die[0] or core[1] < die[1] or core[2] > die[2] or core[3] > die[3] or core[2] <= core[0] or core[3] <= core[1]:
            err.append("CORE_AREA %s is not inside DIE_AREA %s" % (core, die))
    refs = []
    fz = kit / "freeze.json"
    if fz.is_file():
        o = json.loads(read_text(fz)).get("outline_um")
        if o:
            refs.append(("freeze.json outline_um", float(o[0]), float(o[1])))
    if plan_outline:
        refs.append(("bound plan outline", plan_outline[0], plan_outline[1]))
    if not refs:
        err.append("no plan outline to compare (freeze.json outline_um absent and no --plan-outline): DIE_AREA unverified")
    for label, rw, rh in refs:
        if abs(rw - w) > 0.01 or abs(rh - h) > 0.01:
            err.append("DIE_AREA %g x %g != %s %g x %g (x%.2f wide, x%.2f tall)" % (w, h, label, rw, rh, rw / w, rh / h))
    info["refs"] = [[l, a, b] for l, a, b in refs]
    return err, info


# ---------------------------------------------------------------- memory cap
def mem_floor_gb(step, w, h, peaks=None):
    """Area-scaled measured peak x margin for the step, or None when the step has no measurement."""
    step = STEP_ALIASES.get(step, step)
    rows = [r for r in (peaks or MEASURED_PEAKS) if r[0] == step]
    if not rows:
        return None
    area = w * h
    return max(r[3] * area / (r[1] * r[2]) for r in rows) * MEM_MARGIN


def declared_mem_gb(text):
    """--mem N of an ot-run line, --memory=Ng / -m Ng of docker; the smallest cap found (the binding one)."""
    vals = [float(v) for v in re.findall(r"(?<![\w-])--mem(?:=|\s+)(\d+(?:\.\d+)?)\b", text)]
    vals += [float(v) for v in re.findall(r"--memory[= ](\d+(?:\.\d+)?)[gG]\b", text)]
    return min(vals) if vals else None


def mem(kit, step, declared_gb, dims=None):
    if dims is None:
        dims = die_dims(kit)
    if not dims:
        return ["no DIE_AREA: memory need cannot be scaled"], dict(applies=True)
    st = STEP_ALIASES.get(step, step)
    need = mem_floor_gb(st, dims[0], dims[1])
    if need is None:
        return [], dict(applies=False, reason="no measured peak for step %s (known: %s)" % (
            step, ",".join(sorted({r[0] for r in MEASURED_PEAKS}))))
    info = dict(applies=True, step=st, die=list(dims), need_gb=round(need, 1), declared_gb=declared_gb)
    if declared_gb is None:
        return ["step %s needs >= %.0f GB for a %g x %g die: declared memory unknown" % (st, need, *dims)], info
    if declared_gb < need:
        return ["declared %.0f GB < %.0f GB needed for %s on a %g x %g um die (measured peaks x%.2f margin)" % (
            declared_gb, need, st, dims[0], dims[1], MEM_MARGIN)], info
    return [], info


# ---------------------------------------------------------------- tap groups
SEQ_MASTER = re.compile(r"^(?:ASYNC_)?DFF\w*|^DLL\w*|^DHL\w*")
_SEQ_LINE = re.compile(r"^\s*((?:ASYNC_)?DFF\w*|DLL\w*|DHL\w*)\s+(\\\S+|[A-Za-z_][\w$.]*)\s*\(")


def tap_group_scan(netlist, rx):
    """Stream the netlist; apply rx exactly like clock_taps.tcl `regexp -- $OT_TAP_GROUP_RE <instance name> -> g` (unanchored
    search, capture 1 = key) to every sequential cell, in the odb spelling (brackets escaped: authoritative) and the
    plain spelling.  -> (groups_odb {key: n}, groups_plain {key: n}, sinks).  NOTE: Python re stands in for Tcl ARE; the
    constructs used by the plan rows ((?:), [..], \\[ ) behave the same, lookbehind / \\m \\M / \\y do not."""
    pat = re.compile(rx)
    odb, plain, sinks = collections.Counter(), collections.Counter(), 0
    with open(netlist, errors="replace") as fh:
        for line in fh:
            m = _SEQ_LINE.match(line)
            if not m:
                continue
            sinks += 1
            name = plain_name(m.group(2)).strip()
            for spelling, acc in ((odb_name(name), odb), (name, plain)):
                g = pat.search(spelling)
                if g and g.lastindex and g.group(1):
                    acc[g.group(1)] += 1
    return odb, plain, sinks


def tap_groups(kit, netlist=None):
    kit = Path(kit)
    if not (kit / "config.mk").is_file():
        return ["config.mk missing"], dict(applies=True)
    cfg = effective(parse_config_mk(read_text(kit / "config.mk")))
    rx = cfg.get("OT_TAP_GROUP_RE", {}).get("value", "").strip()
    fixed = cfg.get("OT_TAP_GROUP_FIXED", {}).get("value", "").strip()
    if not rx and not fixed:
        return [], dict(applies=False, reason="no tap group in config.mk")
    if fixed and not rx:
        return ["OT_TAP_GROUP_FIXED without OT_TAP_GROUP_RE"], dict(applies=True)
    try:
        re.compile(rx)
    except re.error as exc:
        return ["OT_TAP_GROUP_RE does not compile: %s" % exc], dict(applies=True)
    if "(" not in rx:
        return ["OT_TAP_GROUP_RE has no capture group (clock_taps.tcl uses capture 1 as the key)"], dict(applies=True)
    net = Path(netlist) if netlist else kit / "1_synth_odb.v"
    if not net.is_file():
        return ["netlist %s missing: run right after synthesis" % net], dict(applies=True)
    odb, plain, sinks = tap_group_scan(net, rx)
    err = []
    want = {}
    for item in filter(None, (s.strip() for s in fixed.split(","))):
        k, _, port = item.partition(":")
        want[k] = port
    for k in want:
        if k not in odb:       # clock_taps.tcl:267 error "OT_TAP_GROUP_FIXED group has no sinks"
            hint = " (matches under the unescaped spelling only)" if k in plain else ""
            err.append("OT_TAP_GROUP_FIXED group has no sinks: %s%s" % (k, hint))
    for k in filter(None, (s.strip() for s in cfg.get("OT_TAP_FIXED_BEFORE_RESET_SPLIT", {}).get("value", "").split(","))):
        if k not in want:
            err.append("OT_TAP_FIXED_BEFORE_RESET_SPLIT key %s has no OT_TAP_GROUP_FIXED port" % k)
    if not odb:
        err.append("OT_TAP_GROUP_RE matches none of %d sequential cells (0 groups)" % sinks)
    return err, dict(applies=True, sequential_cells=sinks, groups=len(odb), grouped_sinks=sum(odb.values()),
                     fixed=len(want), groups_plain_spelling=len(plain))


# ---------------------------------------------------------------- hook replacement
HOOK_RE = re.compile(r"(_TCL|_SDC)$")


def _chain_text(kit, entry, seen=None):
    """Text of a kit hook file and every kit file it sources (basename closure)."""
    seen = seen if seen is not None else {}
    p = Path(kit) / Path(entry.replace("/work/", "")).name
    if p in seen or not p.is_file():
        return seen
    seen[p] = read_text(p)
    for tok in re.findall(r"(?:source|read_sdc)\b[^\n]*?([\w.-]+\.(?:tcl|sdc))", seen[p]):
        _chain_text(kit, tok, seen)
    return seen


def hooks(kit, allow=()):
    kit = Path(kit)
    if not (kit / "config.mk").is_file():
        return ["config.mk missing"], dict(applies=True)
    eff = effective(parse_config_mk(read_text(kit / "config.mk")))
    err, replaced = [], 0
    for var, e in sorted(eff.items()):
        if not HOOK_RE.search(var) or var in allow:
            continue
        lost = [(ln, v) for ln, v in e["history"][:-1] if v != e["value"]]
        for ln, v in lost:
            replaced += 1
            names = [Path(t).name for t in v.split() if t.endswith((".tcl", ".sdc"))]
            if not names:
                continue
            root = e["value"].split()[0] if e["value"].split() else ""
            chain = _chain_text(kit, root)
            if not chain:
                err.append("config.mk line %d %s: %s (replacing line %d %s) is not a file of the kit: chaining unverifiable" % (
                    e["line"], var, root, ln, v))
                continue
            blob = "\n".join(chain.values())
            missing = [n for n in names if n not in blob and Path(e["value"].split()[0]).name != n]
            for n in missing:
                err.append("config.mk line %d %s = %s is replaced at line %d by %s, whose chain never sources %s" % (
                    ln, var, v, e["line"], e["value"], n))
    return err, dict(applies=True, hook_vars=sum(1 for v in eff if HOOK_RE.search(v)), replaced=replaced)


# ---------------------------------------------------------------- driver
def check_kit(kit, step=None, mem_gb=None, plan_outline=None, netlist=None, fail_depth=None, fail_inside=False):
    out = {}

    def run(name, fn):
        try:
            errors, info = fn()
        except Exception as exc:      # fail closed
            errors, info = ["check could not run: %s: %s" % (type(exc).__name__, exc)], dict(applies=True)
        verdict = "FAIL" if errors else ("PASS" if info.get("applies", True) else "NA")
        out[name] = dict(verdict=verdict, errors=errors[:60], n_errors=len(errors), info=info)

    run("stations", lambda: stations(kit, fail_depth, fail_inside))
    run("latch", lambda: latch(kit, netlist))
    run("die_area", lambda: die_area(kit, plan_outline))
    if step:
        run("mem", lambda: mem(kit, step, mem_gb))
    run("tap_groups", lambda: tap_groups(kit, netlist))
    run("hooks", lambda: hooks(kit))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("check", choices=("all", "stations", "latch", "die-area", "mem", "hooks", "tap-groups"))
    ap.add_argument("kit", type=Path)
    ap.add_argument("--step", help="3_5 | 5_1_grt | 5_2_route (mem check)")
    ap.add_argument("--mem", type=float, help="declared container memory, GB")
    ap.add_argument("--launch-file", type=Path, help="script/command text holding --mem N (alternative to --mem)")
    ap.add_argument("--plan-outline", help="WxH um of the bound plan row")
    ap.add_argument("--netlist", type=Path)
    ap.add_argument("--fail-depth", type=int, default=None, help="stations: FAIL at this stack depth (default advisory)")
    ap.add_argument("--fail-inside", action="store_true", help="stations: FAIL on a station inside a landing rect")
    ap.add_argument("--json", type=Path)
    a = ap.parse_args(argv)
    declared = a.mem
    if declared is None and a.launch_file:
        declared = declared_mem_gb(read_text(a.launch_file))
    outline = parse_outline(a.plan_outline) if a.plan_outline else None
    res = check_kit(a.kit, a.step, declared, outline, a.netlist, a.fail_depth, a.fail_inside)
    if a.check != "all":
        key = a.check.replace("-", "_")
        if key not in res:
            if key == "mem":
                ap.error("mem check needs --step")
            ap.error("unknown check")
        res = {key: res[key]}
    bad = 0
    for name, row in res.items():
        print("KV_PRECHECK %-9s %s%s" % (name, row["verdict"], "" if not row["n_errors"] else " (%d)" % row["n_errors"]))
        for e in row["errors"][:12]:
            print("   -", e)
        for w in row["info"].get("warnings", [])[:5]:
            print("   ~ WARN", w)
        bad += row["verdict"] == "FAIL"
    if a.json:
        a.json.write_text(json.dumps(res, indent=1) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
