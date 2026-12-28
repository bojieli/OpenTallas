#!/usr/bin/env python3
"""PREFLIGHT-2 (OWNER 10-27): shared fail-closed kit contract checks, run by kit_preflight.py before any allocation.

Static only (no synth, no place): each check is one bug class seen on 10-26/10-27.  Every check returns
(errors, info); an empty error list is PASS, info['applies'] False marks a check with nothing to judge (NA).
The advisory macro geometry checks report SKIP if an instance-based placement lacks the plan contents to measure.

  corner_modes         one mode per corner in every generated sdc/tcl: TT setup vclk 250, FF hold 202.5; no global
                       vclk latency in a hook of a single-mode multi-corner session other than TT; per-mode (MM) kits
                       bind FF through one staged FF SDC (HEAD-CORE-R17 / SIGNOFF-MODES)
  ff_binding           OT_VCLK_FF = sdc_lint insertion_ff_ps = clock_binding ff = 202.5; TT 250 (METHODOLOGY 12.3)
  clock_pin_geometry   CORE kits: every file that places/declares a clock port: M5, centre on the M5 track,
                       >= 0.048 x 0.48 (io.tcl, core_infra_impl.tcl procs + master_core_infra.tcl calls, pins.json)
                       (GEOM-21).  gen_phys PARTITION kits (budget.json partition_budget): every clock port is a
                       die-clock on-ramp (METHODOLOGY 12.7/12.8a): on the partition top layer (budget signal_max, M7),
                       exactly at its plan tap (budget clock.taps_snapped), >= M7 width x PIN_LEN (COORD 10-27)
  rc_calibration       the kit RC file(s) carry signal + clock calibration records (FLOW-RC-1 check_rc_cal)
  duplicate_modules    no module defined twice in VERILOG_FILES (and no file listed twice)
  keep_hook            (* keep *) registers -> SYNTH_CANONICALIZE_TCL keep-regs hook staged and enabled; keep-by-name
                       module lists match a defined module and survive the $paramod rename
  pins_canonical       freeze.json records pins_canon_sha256 (GATE-PINS-2) and the kit pin file's canonical sha equals
                       it (and the plan pin file's, when the plan file is reachable)
  mesh_vias            kit clock-mesh inputs have a VIA89 at every strap crossing (mesh-vias-g0)
  macro_channels       every macro column has a >= MIN_CHANNEL_UM routing channel on both sides (vertical) and every
                       stacked column an interior horizontal channel
  clock_entry_clear    no clock entry lies over a macro
  island_macro_clear   no macro (+ MACRO_PLACE_HALO) over a plan island_ft rect: static sites clear, or the core_flow
                       island_macro_guard hooks staged for rtl_macro_placer (COORD 10-27)
  macro_pin_grid       every signal pin of every statically placed hard macro has a preferred-direction routing track
                       of its layer inside the pin (pitch = tech LEF PITCH, offsets = the kit's make_tracks, else the
                       ASAP7 platform make_tracks), i.e. the macro origin keeps its pins on the track grid (FLOW-GEN-2
                       (f): KV pv_pair, a pair 18 nm off the M4 grid: 794 off-grid pin warnings, DRT-0255)
  edge_obstruction_hooks  no PRE/POST_DETAIL_ROUTE hook that blocks the tracks along macro edges (COL-ABUT, abut_g0.py)
  plan_fidelity        REPORT-ONLY: the plan the kit is judged against still describes its static macro sites
                       (macro_place.tcl not rewritten after kit_plan.json; no site off its plan by > PLAN_ENVELOPE_UM
                       without a macro_moves.json row)
  plan_frame           REPORT-ONLY: config.mk DIE_AREA extent == the plan's partition_types[type].outline_um
"""
import hashlib
import json
import math
import re
import sys
import time
from functools import cached_property
from pathlib import Path

import pin_width as PW

TT_PS, FF_PS = 250.0, 202.5          # METHODOLOGY 12.3 common core latency (TT setup / FF hold)
TOL = 1e-3
CLOCK_PIN_MIN = PW.CLOCK_ENTRY_SIZE  # GEOM-21 length; legal minimum width of M5
MIN_CHANNEL_UM = 10.8                # 2 x 4.32 halo + 8 rows (HBM-MU-QUAD-6 ASK 07:52; ruling pending)
RC_CAL_LAYERS = ("M2", "M3", "M4", "M5", "M6", "M7")

_NUM = r"([-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)"
_VCLK_LAT = re.compile(r"set_clock_latency\b[^\n;]*?-source\s+(?:-(?:early|late|rise|fall)\s+)*" + _NUM +
                       r"[^\n;]*\[get_clocks\s+\{?\s*vclk\s*\}?\s*\]")
_VCLK_LAT_ANY = re.compile(r"set_clock_latency\b[^\n;]*\[get_clocks\s+\{?\s*vclk\s*\}?\s*\]")


def _mk(kd):
    p = Path(kd) / "config.mk"
    v = {}
    if not p.is_file():
        return v
    for line in p.read_text().replace("\\\n", " ").splitlines():
        if line.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s*(?:override\s+)?(?:export\s+)?([A-Za-z_]\w*)\s*[:?]?=\s*(.*?)\s*$", line)
        if m:
            v[m.group(1)] = m.group(2)
    return v


def _num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def _eq(a, b):
    return a is not None and abs(float(a) - float(b)) <= TOL


def _kfile(kd, value):
    """kit file for a config value (/work/x -> kit/x); None for platform or host paths."""
    if value.startswith("/work/"):
        return Path(kd) / value[6:]
    if not value.startswith("/"):
        return Path(kd) / value
    return None


def _strip_tcl_comment(line):
    s = line.lstrip()
    return "" if s.startswith("#") else line


def _depth_lines(text):
    """(depth at line start, line) for Tcl text; braces counted outside comment lines."""
    d = 0
    for line in text.splitlines():
        code = _strip_tcl_comment(line)
        yield d, code
        d += code.count("{") - code.count("}")
        d = max(d, 0)


def _hook_files(kd, cfg):
    """kit Tcl/SDC files run by the flow: config *_TCL / *_SDC hooks and every kit file they source (closure)."""
    kd = Path(kd)
    todo = []
    for k, v in cfg.items():
        if k.endswith(("_TCL", "_SDC")) or k in ("SDC_FILE",):
            for w in v.split():
                f = _kfile(kd, w)
                if f is not None and f.is_file():
                    todo.append(f)
    seen = {}
    names = {p.name: p for p in kd.glob("*") if p.suffix in (".tcl", ".sdc")}
    while todo:
        f = todo.pop()
        if f in seen:
            continue
        seen[f] = True
        for tok in re.findall(r"(?:source|read_sdc)\b[^\n]*?([\w.-]+\.(?:tcl|sdc))", f.read_text(errors="replace")):
            if tok in names and names[tok] not in seen:
                todo.append(names[tok])
    return list(seen)


def _plan_reference(kd):
    """HEAD-94 11-11 (COORD): the (tt, ff) vclk latency the kit's PLAN assigns, from the kit's own sdc_lint.json (plan
    clock.insertion_ps / insertion_ff_ps as gen_phys wrote them) else clock_binding.json insertion_ps; None when the plan
    gives none (then the 12.3 default TT_PS / FF_PS applies).  Compared with the same TOL as before: the plan's
    insertion_tol_ps is the seam-hold window, not an equality tolerance, and is not used here."""
    kd = Path(kd)
    tt = ff = None
    lint = kd / "sdc_lint.json"
    if lint.is_file():
        try:
            d = json.loads(lint.read_text())
            tt, ff = _num(d.get("insertion_ps")), _num(d.get("insertion_ff_ps"))
        except (ValueError, TypeError):
            tt = ff = None
    if tt is None:
        cb = kd / "clock_binding.json"
        if cb.is_file():
            try:
                ins = json.loads(cb.read_text()).get("insertion_ps") or {}
                tt, ff = _num(ins.get("tt")), _num(ins.get("ff"))
            except (ValueError, TypeError, AttributeError):
                tt = ff = None
    if tt is None:
        return None
    return tt, (ff if ff is not None else FF_PS if _eq(tt, TT_PS) else tt)


# ---------------------------------------------------------------------------------------------- 1 corner modes
def corner_modes(kd):
    kd = Path(kd)
    cfg, err = _mk(kd), []
    import core_io_reference as CIR
    try:
        reference = CIR.load(kd)
    except ValueError as ex:
        return [str(ex)], dict(applies=True)
    tt_ps, ff_ps = (reference["tt"], reference["ff"]) if reference else (_plan_reference(kd) or (TT_PS, FF_PS))
    sdc = kd / "constraint.sdc"
    if not sdc.is_file():
        return ["constraint.sdc missing"], dict(applies=True)
    tt = [float(m.group(1)) for m in _VCLK_LAT.finditer(sdc.read_text())]
    if len(tt) != 1 or not _eq(tt[0], tt_ps):
        err.append(f"constraint.sdc vclk source latency {tt} is not exactly one line = TT {tt_ps:g} (12.3)")
    corners = cfg.get("CORNERS", "").split()
    mm = cfg.get("OT_HOLD_MM", "0") == "1"
    if mm:
        if [c.lower() for c in corners] != ["tc", "bc"] or cfg.get("OT_MM_SETUP_CORNER") != "tc":
            err.append(f"OT_HOLD_MM=1 with CORNERS {cfg.get('CORNERS')!r} / OT_MM_SETUP_CORNER "
                       f"{cfg.get('OT_MM_SETUP_CORNER')!r}: need one TT setup mode (tc) + one FF hold mode (BC)")
        f = _kfile(kd, cfg.get("OT_MM_FF_SDC", ""))
        if f is None or not f.is_file():
            err.append(f"OT_HOLD_MM=1 but OT_MM_FF_SDC {cfg.get('OT_MM_FF_SDC')!r} is not a staged kit file")
        else:
            ff = [float(m.group(1)) for m in _VCLK_LAT.finditer(f.read_text())]
            if len(ff) != 1 or not _eq(ff[0], ff_ps):
                err.append(f"{f.name} (FF mode SDC) vclk latency {ff} is not exactly one line = FF {ff_ps:g}")
    hooks = _hook_files(kd, cfg)
    for f in hooks:
        if f.name == "constraint.sdc" or (mm and f.name == Path(cfg.get("OT_MM_FF_SDC", "")).name):
            continue
        for depth, line in _depth_lines(f.read_text(errors="replace")):
            m = _VCLK_LAT.search(line)
            if not m or depth:
                continue
            v = float(m.group(1))
            if mm:
                err.append(f"{f.name}: global vclk latency {v:g} in a per-mode (MM) session: binds both modes "
                           "(phantom corner); bind FF through OT_MM_FF_SDC only")
            elif len(corners) > 1 and not _eq(v, tt_ps):
                err.append(f"{f.name}: global vclk latency {v:g} applied to every corner of the single-mode "
                           f"session CORNERS '{' '.join(corners)}' (TT scene timed at {v:g}, not TT {tt_ps:g})")
    # every literal vclk latency anywhere in the kit's generated Tcl/SDC is one of the two corner values
    for f in sorted(list(kd.glob("*.tcl")) + list(kd.glob("*.sdc"))):
        for line in f.read_text(errors="replace").splitlines():
            if not _strip_tcl_comment(line):
                continue
            m = _VCLK_LAT.search(line)
            if m and not (_eq(float(m.group(1)), tt_ps) or _eq(float(m.group(1)), ff_ps)):
                err.append(f"{f.name}: vclk latency {float(m.group(1)):g} is neither TT {tt_ps:g} nor FF {ff_ps:g}")
    for p in kd.glob("eco_modes*.json"):
        d = json.loads(p.read_text())
        if not (_eq(d.get("ot_vclk_tt"), tt_ps) and _eq(d.get("ot_vclk_ff"), ff_ps)):
            err.append(f"{p.name}: ECO modes TT {d.get('ot_vclk_tt')} / FF {d.get('ot_vclk_ff')} != {tt_ps:g}/{ff_ps:g}")
    return list(dict.fromkeys(err)), dict(applies=True, corners=corners, per_mode=mm, hooks=sorted(f.name for f in hooks))


# ---------------------------------------------------------------------------------------------- 2 FF binding
def ff_binding(kd):
    kd = Path(kd)
    cfg, err = _mk(kd), []
    import core_io_reference as CIR
    try:
        reference = CIR.load(kd)
    except ValueError as ex:
        return [str(ex)], dict(applies=True)
    tt_ps, ff_ps = (reference["tt"], reference["ff"]) if reference else (_plan_reference(kd) or (TT_PS, FF_PS))
    if reference:
        err += CIR.binding_errors(kd, reference)
    vals = dict(OT_VCLK_TT=_num(cfg.get("OT_VCLK_TT")), OT_VCLK_FF=_num(cfg.get("OT_VCLK_FF")))
    lint = kd / "sdc_lint.json"
    if lint.is_file():
        d = json.loads(lint.read_text())
        vals.update(sdc_lint_insertion_ps=_num(d.get("insertion_ps")), sdc_lint_insertion_ff_ps=_num(d.get("insertion_ff_ps")))
    else:
        err.append("sdc_lint.json missing")
    cb = kd / "clock_binding.json"
    if cb.is_file():
        ins = json.loads(cb.read_text()).get("insertion_ps") or {}
        vals.update(clock_binding_tt=_num(ins.get("tt")), clock_binding_ff=_num(ins.get("ff")))
    fz = kd / "freeze.json"
    if fz.is_file():
        d = json.loads(fz.read_text())
        for k in ("insertion_ff_ps", "ff_bound_ps"):
            if k in d:
                vals["freeze_" + k] = _num(d[k])
    for k, v in vals.items():
        want = ff_ps if ("FF" in k or k.endswith(("_ff", "_ff_ps", "bound_ps"))) else tt_ps
        if not _eq(v, want):
            err.append(f"{k} = {v} (must be {want:g}: 12.3 TT setup {tt_ps:g} / FF hold {ff_ps:g})")
    return err, dict(applies=True, values=vals)


# ---------------------------------------------------------------------------------------------- 3 clock pin
def clock_ports(kd):
    kd = Path(kd)
    ports = set()
    sdc = kd / "constraint.sdc"
    if sdc.is_file():
        for m in re.finditer(r"create_clock\b[^\n]*\[get_ports\s+(\{[^}]*\}|[^\]\s]+)\s*\]", sdc.read_text()):
            ports.update(m.group(1).strip("{}").split())
    pj = kd / "pins.json"
    if pj.is_file():
        for p in _kit_pins(json.loads(pj.read_text())):
            if p.get("clock") or p.get("clock_entry") or p.get("is_clock_entry"):
                ports.add(p["name"])
    return ports


def _base(n):
    return re.sub(r"\[0\]$", "", n)


def _is_clock(name, ports):
    return name in ports or _base(name) in {_base(p) for p in ports}


PARTITION_CLOCK_MIN = (0.032, 0.192)   # M7 min width x gen_phys PIN_LEN_UM (die-clock on-ramp, 12.7)


def partition_budget(kd):
    """budget.json of a gen_phys partition kit (schema partition_budget), else None (core / other kits)."""
    kd = Path(kd)
    if is_core_kit(kd):
        return None
    try:
        b = json.loads((kd / "budget.json").read_text())
    except (OSError, ValueError):
        return None
    return b if "partition_budget" in str(b.get("schema", "")) else None


def _physical_clock_layer(bud):
    """The declared physical on-ramp defaults to the old signal layer."""
    signal = bud.get("signal_max")
    clk = bud.get("clock") or {}
    physical = clk.get("pin_layer", signal)
    if "pin_layer" in clk and (not _metal_layer(physical) or not _metal_layer(signal)
                               or int(physical[1:]) > int(signal[1:])):
        return signal, "budget.json: invalid clock.pin_layer"
    return physical, None


def _metal_layer(value):
    return isinstance(value, str) and re.fullmatch(r"M[1-9]\d*", value)


def _partition_clock_pin_geometry(kd, bud):
    """COORD 10-27 ruling 2: GEOM-21 is a CORE rule; a partition die-clock pin is the M7 mesh drop / on-ramp of 12.7,
    placed exactly at its plan tap."""
    import master_slice as MS
    ports, err, seen, entries = clock_ports(kd), [], {}, []
    if not ports:
        return ["no clock port found (constraint.sdc create_clock / pins.json clock)"], dict(applies=True)
    clk = bud.get("clock") or {}
    taps = {d["name"]: tuple(map(float, d["xy"])) for d in (clk.get("taps_snapped") or []) if d.get("xy")}
    # FLOW-11 10-30: plan PHY-edge clock pins (budget clock.edge_clocks, gen_phys) are plan clock pins as well
    for d in clk.get("edge_clocks") or []:
        try:
            name, want = d["name"], tuple(float(v) for v in d["xy"])
            if len(want) != 2 or not all(math.isfinite(v) for v in want):
                raise ValueError
        except (KeyError, TypeError, ValueError):
            err.append("budget.json: invalid clock.edge_clocks entry")
            continue
        if name in taps and any(abs(a-b) > TOL for a, b in zip(taps[name], want)):
            err.append(f"budget.json: edge clock {name} conflicts with a plan tap")
            continue
        taps[name] = want
    top = bud.get("signal_max")
    physical, layer_error = _physical_clock_layer(bud)
    if layer_error:
        err.append(layer_error)
    entry_layers, off_track, track_unread, track_skipped = [], [], [], []
    declared_layers = {}
    landing_file = Path(kd) / "landing_contract.json"
    if landing_file.is_file():
        try:
            landing = json.loads(landing_file.read_text())
            for pin in landing.get("pins", []):
                if pin.get("kind") != "clock" or pin.get("dir") != "in":
                    continue
                name, xy = pin.get("name"), pin.get("xy_um")
                if (not isinstance(name, str) or not isinstance(xy, list) or len(xy) != 2
                        or any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v)
                               for v in xy)):
                    err.append("landing_contract.json: invalid physical clock pin declaration")
                    continue
                # QC-CB-GEN-1115 L6 (FABLE-PD-QC-1115 point 4): an N/S-face fclk_in_* entry is a VERTICAL pin; the partition top layer
                # (M8) is horizontal, so the by-design layer is the top vertical layer one below it (M7).  Accepted only for a
                # landing-contract clock pin whose layer is exactly one below the top; anything else still fails.
                top_n = int(top[1:]) if isinstance(top, str) and re.fullmatch(r"M\d+", top) else None
                if pin.get("layer") != top and not (top_n and pin.get("layer") == f"M{top_n - 1}"):
                    err.append(f"landing_contract.json: clock {name} on {pin.get('layer')}, not {top}")
                    continue
                want = tuple(float(v) for v in xy)
                if name in taps and any(abs(a-b) > TOL for a, b in zip(taps[name], want)):
                    err.append(f"landing_contract.json: clock {name} conflicts with budget plan tap")
                    continue
                taps[name] = want
                declared_layers[_base(name)] = pin["layer"]
        except (OSError, ValueError, TypeError, AttributeError):
            err.append("landing_contract.json: invalid physical clock pin metadata")
    pad_file = Path(kd) / 'pad_clock.json'
    if pad_file.is_file():
        try:
            pad = json.loads(pad_file.read_text())
            if pad.get('schema') != 'opentallas.pad_clock.v1' or not isinstance(pad.get('pins'), list):
                raise ValueError('invalid typed pad clock schema')
            for pin in pad['pins']:
                name, xy = pin['name'], pin['xy_um']
                if pin['dir'] not in ('in', 'out') or pin['layer'] != physical or not isinstance(xy, list) or len(xy) != 2 or any(not math.isfinite(float(v)) for v in xy):
                    raise ValueError('invalid typed pad clock geometry')
                ports.add(name)
                if name in taps and any(abs(a-b) > TOL for a, b in zip(taps[name], xy)):
                    err.append(f'pad_clock.json: clock {name} conflicts with budget plan tap')
                taps[name] = tuple(map(float, xy))
                declared_layers[_base(name)] = pin['layer']
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            err.append('pad_clock.json: invalid physical pad clock metadata')
    if not top:
        err.append("budget.json has no signal_max (partition top layer)")
    for f in sorted(Path(kd).glob("*.tcl")):
        for line in f.read_text(errors="replace").splitlines():
            if not _strip_tcl_comment(line):
                continue
            m = re.match(r"^\s*place_pin\s+-pin_name\s+(\{[^}]*\}|\S+)(.*)$", line)
            if not m:
                continue
            n = m.group(1).strip("{}").strip()
            if n.startswith("$") or not _is_clock(n, ports):
                continue
            seen[_base(n)] = seen.get(_base(n), 0) + 1
            lm = re.search(r"-layer\s+(\S+)", line)
            xm = re.search(r"-location\s+\{\s*" + _NUM + r"\s+" + _NUM + r"\s*\}", line)
            sm = re.search(r"-pin_size\s+\{\s*" + _NUM + r"\s+" + _NUM + r"\s*\}", line)
            layer = lm.group(1) if lm else None
            src = f.name
            want_layer = declared_layers.get(_base(n), physical)
            if layer != want_layer:
                err.append(f"{src}: partition clock {n} on {layer}, not the partition top layer {want_layer} (12.7 on-ramp)")
            if not sm or min(float(sm.group(1)), float(sm.group(2))) < PARTITION_CLOCK_MIN[0] - 1e-6 or \
                    max(float(sm.group(1)), float(sm.group(2))) < PARTITION_CLOCK_MIN[1] - 1e-6:
                err.append(f"{src}: partition clock {n} pin_size {sm.groups() if sm else None} < "
                           f"{PARTITION_CLOCK_MIN[0]}x{PARTITION_CLOCK_MIN[1]}")
            if not xm:
                err.append(f"{src}: partition clock {n}: no static location")
                track_skipped.append(f"{src}: {n} has no static location")
                continue
            x, y = float(xm.group(1)), float(xm.group(2))
            entries.append((src, n, x, y))
            entry_layers.append((src, n, layer, want_layer))
            want = taps.get(n) or taps.get(_base(n))
            if want is None:
                err.append(f"{src}: partition clock {n} is not a plan tap (budget.json clock.taps_snapped / edge_clocks / landing_contract.json clock pins)")
            elif abs(want[0] - x) > TOL or abs(want[1] - y) > TOL:
                err.append(f"{src}: partition clock {n} at ({x:g}, {y:g}) != plan tap ({want[0]:g}, {want[1]:g}) (12.8a)")
            if layer != want_layer or not layer:
                track_skipped.append(f"{src}: {n} on {layer}, not {want_layer}")
            else:
                try:
                    if not MS.on_track(kd, layer, x, y):
                        err.append(f"{src}: partition clock {n} centre ({x:g}, {y:g}) off the {layer} track")
                        off_track.append(dict(file=src, pin=n, layer=layer, xy_um=[x, y]))
                except ValueError as e:
                    err.append(f"{src}: partition clock {n}: {e}")
                    track_unread.append(dict(file=src, why=f"{src}: {n} on {layer}: {e}"))
    for p in sorted(ports):
        if _base(p) not in seen:
            err.append(f"clock {p}: no static placement found in any kit file")
    return list(dict.fromkeys(err)), dict(applies=True, kind="partition", clock_ports=sorted(ports), placements=seen,
                                          entries=[list(e) for e in entries], entry_layers=entry_layers,
                                          off_track=off_track, track_unread=track_unread, track_skipped=track_skipped,
                                          rule="12.7 M7 on-ramp at plan tap")


def clock_pin_geometry(kd):
    import master_slice as MS
    kd = Path(kd)
    bud = partition_budget(kd)
    if bud is not None:
        return _partition_clock_pin_geometry(kd, bud)
    ports, err, seen = clock_ports(kd), [], {}
    if not ports:
        return ["no clock port found (constraint.sdc create_clock / pins.json clock)"], dict(applies=True)
    entries, widths = [], []             # widths: kits drawn before 2026-12-25 only warn, a running build is not stopped

    def judge(src, name, layer, x, y, w, h):
        seen[_base(name)] = seen.get(_base(name), 0) + 1
        if layer != "M5":
            err.append(f"{src}: clock {name} on {layer}, not M5")
        if w is None or h is None or w < CLOCK_PIN_MIN[0] - 1e-6 or h < CLOCK_PIN_MIN[1] - 1e-6:
            err.append(f"{src}: clock {name} pin_size {w}x{h} < {CLOCK_PIN_MIN[0]}x{CLOCK_PIN_MIN[1]} (GEOM-21)")
        elif PW.error(layer, w, h):
            widths.append(f"{src}: clock {name}: {PW.error(layer, w, h)}; redraw the pin before detailed route")
        if layer == "M5" and x is not None:
            try:
                if not MS.on_track(kd, "M5", x, y):
                    err.append(f"{src}: clock {name} centre ({x:g}, {y:g}) off the M5 routing track (GEOM-21)")
            except ValueError as e:
                err.append(f"{src}: clock {name}: {e}")
        if x is not None:
            entries.append((src, name, x, y))

    procs = {}   # proc name -> (layer, w, h) for procs that place_pin a variable pin name
    tcls = sorted(kd.glob("*.tcl"))
    for f in tcls:
        txt = f.read_text(errors="replace")
        for m in re.finditer(r"^proc\s+(\S+)\s+\{([^}]*)\}\s*\{(.*?)^\}", txt, re.M | re.S):
            pm = re.search(r"place_pin\s+-pin_name\s+\$\w+\s+-layer\s+(\S+)[^\n]*?-pin_size\s+\{\s*([\d.]+)\s+([\d.]+)\s*\}",
                           m.group(3))
            if pm:
                procs[m.group(1)] = (pm.group(1), float(pm.group(2)), float(pm.group(3)))
    for f in tcls:
        for line in f.read_text(errors="replace").splitlines():
            if not _strip_tcl_comment(line):
                continue
            m = re.match(r"^\s*place_pin\s+-pin_name\s+(\{[^}]*\}|\S+)(.*)$", line)
            if m:
                n = m.group(1).strip("{}").strip()
                if n.startswith("$") or not _is_clock(n, ports):
                    continue
                lm = re.search(r"-layer\s+(\S+)", line)
                xm = re.search(r"-location\s+\{\s*" + _NUM + r"\s+" + _NUM + r"\s*\}", line)
                sm = re.search(r"-pin_size\s+\{\s*" + _NUM + r"\s+" + _NUM + r"\s*\}", line)
                judge(f.name, n, lm.group(1) if lm else None, float(xm.group(1)) if xm else None,
                      float(xm.group(2)) if xm else None, float(sm.group(1)) if sm else None,
                      float(sm.group(2)) if sm else None)
                continue
            toks = line.split()
            if toks and toks[0] in procs and len(toks) >= 4:
                n = toks[1].strip("{}")
                if not _is_clock(n, ports):
                    continue
                lay, w, h = procs[toks[0]]
                xy = [_num(t.strip("{}")) for t in toks[2:]]
                xy = [v for v in xy if v is not None][:2]
                judge(f"{f.name}->{toks[0]}", n, lay, *(xy + [None, None])[:2], w, h)
    # Native multiPORT entries use OpenDB boxes rather than place_pin. Reuse
    # the emitted-metal check; pins.json alone must never establish placement.
    pj = kd / "pins.json"
    if pj.is_file() and (kd / "io.tcl").is_file():
        rows = _kit_pins(json.loads(pj.read_text()))
        native = {p["name"]: p for p in rows if "native_rects" in p}
        for p in placed_pins(kd):
            name = p["name"]
            if name not in native or _base(name) in seen or not _is_clock(name, ports):
                continue
            boxes = [b for b in native[name]["native_rects"] if len(b) == 5 and b[0] == p["layer"]
                     and b[1] <= p["x"] <= b[3] and b[2] <= p["y"] <= b[4]]
            box = max(boxes, key=lambda b: (b[3] - b[1]) * (b[4] - b[2]))
            judge("io.tcl native multiPORT", name, p["layer"], p["x"], p["y"],
                  box[3] - box[1], box[4] - box[2])
    placed = {n for n in seen}
    # pins.json does not place pins; a clock entry it declares differently from the placing files is reported
    # (die pin match reads the pin file) but is not a placement FAIL here.
    warnings, placing_errors = [], len(err)
    pj = kd / "pins.json"
    if pj.is_file():
        for p in _kit_pins(json.loads(pj.read_text())):
            if _is_clock(p["name"], ports):
                sz = p.get("size") or [p.get("w"), p.get("h")]
                judge("pins.json", p["name"], p.get("layer"), _num(p.get("x")), _num(p.get("y")),
                      _num(sz[0]) if sz else None, _num(sz[1]) if sz else None)
        warnings, err = err[placing_errors:], err[:placing_errors]
    for p in sorted(ports):
        if _base(p) not in placed:
            err.append(f"clock {p}: no static placement found in any kit file (cannot verify M5 entry)")
    return list(dict.fromkeys(err)), dict(applies=True, clock_ports=sorted(ports), placements=seen,
                                          entries=[list(e) for e in entries if e[0] != "pins.json"],
                                          pins_json_warnings=list(dict.fromkeys(warnings))[:20],
                                          pin_width_warnings=list(dict.fromkeys(widths))[:20])


# ---------------------------------------------------------------------------------------------- 4 RC calibration
def check_rc_text(txt):
    """FLOW-RC-1 check_rc_cal (claude/flow-rc-1027@2bbe885e4 tools/die_plan/core_flow.py), as a findings list."""
    rec = dict(re.findall(r"^#\s*OT_RC_CAL\s+(signal|clock)\s+(\S.*)$", txt, re.M))
    miss = [f"# OT_RC_CAL {k} record" for k in ("signal", "clock") if k not in rec]
    miss += [f"set_wire_rc -{k}" for k in ("signal", "clock")
             if not re.search(rf"^set_wire_rc\s+-{k}\s+-resistance\s+\S+\s+-capacitance\s+\S+", txt, re.M)]
    miss += [f"set_layer_rc {L}" for L in RC_CAL_LAYERS
             if not re.search(rf"^set_layer_rc\s+-layer\s+{L}\s+-resistance\s+\S+\s+-capacitance\s+\S+", txt, re.M)]
    return miss, rec


def rc_calibration(kd):
    kd = Path(kd)
    cfg, err, recs = _mk(kd), [], {}
    files = []
    for k in ("SET_RC_TCL", "LAYER_PARASITICS_FILE"):
        v = cfg.get(k, "").strip()
        if not v:
            continue
        f = _kfile(kd, v)
        if f is None:
            err.append(f"{k} {v}: not a staged kit RC file (platform default RC is uncalibrated)")
        elif not f.is_file():
            err.append(f"{k} {v}: missing")
        elif f not in files:
            files.append(f)
    if not files and not err:
        err.append("no SET_RC_TCL / LAYER_PARASITICS_FILE: kit runs on the platform RC (no signal/clock calibration)")
    for f in files:
        miss, rec = check_rc_text(f.read_text(errors="replace"))
        recs[f.name] = rec
        if miss:
            err.append(f"{f.name}: no {', '.join(miss)} (FLOW-RC-1: signal + clock calibration required)")
    return err, dict(applies=True, files=[f.name for f in files], records=recs)


# ---------------------------------------------------------------------------------------------- 5 duplicate modules
_MOD = re.compile(r"^\s*(?:\(\*.*?\*\)\s*)*(?:module|macromodule)\s+(?:automatic\s+|static\s+)?(\\\S+|[A-Za-z_][\w$]*)",
                  re.M)


def _strip_v(text):
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    return re.sub(r"//[^\n]*", "", text)


def sources(kd):
    import rtl_lint
    return rtl_lint._kit_sources(Path(kd))


def duplicate_modules(kd):
    err, where, listed = [], {}, {}
    for p in sources(kd):
        key = str(p.resolve()) if p.exists() else str(p)
        listed[key] = listed.get(key, 0) + 1
        if not p.is_file():
            err.append(f"source {p} missing")
            continue
        for m in _MOD.finditer(_strip_v(p.read_text(errors="replace"))):
            where.setdefault(m.group(1), []).append(p.name)
    err += [f"source listed {n} times: {k}" for k, n in listed.items() if n > 1]
    err += [f"module {m} defined {len(fs)} times ({', '.join(fs)})" for m, fs in sorted(where.items()) if len(fs) > 1]
    return err, dict(applies=True, modules=len(where), files=len(listed))


# ---------------------------------------------------------------------------------------------- 6 keep hook
_KEEP_ATTR = re.compile(r"\(\*[^*]*?\bkeep\b(?!_)(?:\s*=\s*(\"?)(?:1|true|TRUE|yes)\1)?[^*]*\*\)")
_KEEP_OFF = re.compile(r"\(\*[^*]*?\bkeep\b(?!_)\s*=\s*\"?(?:0|false|FALSE|no)\"?[^*]*\*\)")


def keep_hook(kd):
    kd = Path(kd)
    cfg, err = _mk(kd), []
    texts = {p.name: _strip_v(p.read_text(errors="replace")) for p in sources(kd) if p.is_file()}
    keeps = sum(len(_KEEP_ATTR.findall(t)) - len(_KEEP_OFF.findall(t)) for t in texts.values())
    info = dict(applies=False, keep_attrs=keeps)
    if keeps > 0:
        info["applies"] = True
        hook = _kfile(kd, cfg.get("SYNTH_CANONICALIZE_TCL", "") or "/")
        if hook is None or not cfg.get("SYNTH_CANONICALIZE_TCL") or not hook.is_file():
            err.append(f"{keeps} (* keep *) register attributes but SYNTH_CANONICALIZE_TCL "
                       f"{cfg.get('SYNTH_CANONICALIZE_TCL')!r} is not a staged keep-regs hook: opt_merge folds the copies")
        else:
            t = hook.read_text(errors="replace")
            if not (re.search(r"a:keep", t) and re.search(r"setattr\s+-set\s+keep\s+1", t)):
                err.append(f"{hook.name}: not the keep-regs hook (no w:* a:keep selection / setattr -set keep 1)")
        if cfg.get("OT_KEEP_REGS", "1").strip() == "0":
            err.append("OT_KEEP_REGS=0 disables the keep-regs hook while the RTL declares keep registers")
    # keep-by-name module lists must match a defined module, and a parameterised module instantiated with
    # parameter overrides is renamed $paramod$...\name by Yosys: a plain-name keep then matches nothing.
    defined = {m.group(1) for t in texts.values() for m in _MOD.finditer(t)}
    paramd = {m.group(1) for t in texts.values()
              for m in re.finditer(r"^\s*(?:\(\*.*?\*\)\s*)*module\s+([A-Za-z_]\w*)\s*(?:import\s[^;]*;\s*)?#\s*\(", t, re.M)}
    attr_kh = {m.group(1) for t in texts.values()
               for m in re.finditer(r"\(\*[^*]*\bkeep_hierarchy\b[^*]*\*\)\s*module\s+([A-Za-z_]\w*)", t)}
    overridden = {m for m in paramd if any(re.search(r"(?<![\w$])" + re.escape(m) + r"\s*#\s*\(", t) for t in texts.values())}
    named = set()
    for k, v in cfg.items():
        if re.search(r"KEEP.*MODULE|KEEP_HIER", k):
            named |= set(v.split())
    for f in kd.glob("*.tcl"):
        for m in re.finditer(r"setattr\s+-mod\s+-set\s+keep_hierarchy\s+\S+\s+([^\n;\]]+)", f.read_text(errors="replace")):
            named |= {w.strip("{}") for w in m.group(1).split() if not w.startswith(("@", "-", "$::"))}
    for n in sorted(named):
        if any(c in n for c in "*?"):
            if n.startswith("$paramod") or n.startswith("*"):
                continue
            base = n
        else:
            base = n
        if base not in defined:
            err.append(f"keep module {n}: no such module in the source list (keep matches nothing)")
        elif base in overridden and base not in attr_kh:
            err.append(f"keep module {n}: parameterised and instantiated with overrides -> Yosys renames it "
                       f"$paramod...\\{n}; the name-based keep matches nothing (keep by source attribute or "
                       "post-rename name)")
    if named:
        info["applies"] = True
    info.update(named_keep_modules=sorted(named), paramod_renamed=sorted(overridden & named))
    return err, info


# ---------------------------------------------------------------------------------------------- 7 pins canonical
def _kit_pins(doc):
    rows = doc.get("pins", []) if isinstance(doc, dict) else doc
    out = []
    for p in rows:
        p = dict(p)
        if "name" not in p:
            b, bit = p.get("bus"), p.get("bit")
            p["name"] = b if bit is None else f"{b}[{bit}]"
        out.append(p)
    return out


def _canon(doc, outline):
    import die_sta_related as DSR
    d = dict(doc) if isinstance(doc, dict) else dict(pins=doc)
    d["pins"] = _kit_pins(d)
    return DSR.canon_sha256(DSR.canon_pins(d, outline))


def placed_pins(kd):
    """the kit's placed pin set in plan pin-file form [{name, layer, x, y}] (pin centres) from io.tcl, without the
    kit-added pins of pins_added.json (they are not plan pins)."""
    kd = Path(kd)
    added = set()
    pa = kd / "pins_added.json"
    if pa.is_file():
        d = json.loads(pa.read_text())
        for p in (d.get("added", []) if isinstance(d, dict) else d):
            added.add(p if isinstance(p, str) else (p.get("name") or
                      (p["bus"] if p.get("bit") is None else f"{p['bus']}[{p['bit']}]")))
    pins = {}
    lines = (kd / "io.tcl").read_text(errors="replace").splitlines()
    # Native multiPORT pins have one logical plan centre and several exact
    # original LEF rectangles. They are emitted through OpenDB, not place_pin.
    # Read the actual emitted boxes and accept metadata only when ALL boxes
    # match and the unchanged logical anchor lies inside its declared layer metal.
    meta_file = kd / "pins.json"
    meta = {}
    declared_shapes = set()
    if meta_file.is_file():
        data = json.loads(meta_file.read_text())
        rows = data.get("pins", []) if isinstance(data, dict) else data
        for row in rows:
            if isinstance(row, dict) and row.get("declared_native_shape") is True:
                name = row["bus"] if row.get("bit") is None else f"{row['bus']}[{row['bit']}]"
                declared_shapes.add(name)
            if isinstance(row, dict) and "native_rects" in row:
                name = row["bus"] if row.get("bit") is None else f"{row['bus']}[{row['bit']}]"
                meta[name] = row
    native, active = {}, None
    for line in lines:
        hit = re.fullmatch(r"set ot_mp_bt \[\[ord::get_db_block\] findBTerm \{([^}]+)\}\]", line.strip())
        if hit:
            active = hit.group(1)
            native.setdefault(active, [])
            continue
        if active and line.startswith("odb::dbBox_create $ot_mp_bp "):
            lay = re.search(r"findLayer (M[0-9]+)\]", line)
            values = re.findall(r"round\(([-+]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+))\*\$ot_mp_u\)", line)
            if lay and len(values) == 4:
                native[active].append((lay.group(1), *map(float, values)))
            else:
                native[active].append(("MALFORMED",))
    for name, boxes in native.items():
        if name in added or name not in meta:
            continue
        row = meta[name]
        expected = [tuple(box) for box in row["native_rects"]]
        from native_pin_contract import native_rects_match
        if native_rects_match(row, boxes):
            pins[name] = dict(name=name, layer=row["layer"], x=row["x"], y=row["y"])
    for line in lines:
        m = re.match(r"\s*place_pin\s+-pin_name\s+(\{[^}]*\}|\S+)\s+-layer\s+(\S+)\s+-location\s+\{\s*" + _NUM +
                     r"\s+" + _NUM + r"\s*\}", line)
        if m and m.group(1).strip("{}").strip() not in added:
            n = m.group(1).strip("{}").strip()
            pins[n] = dict(name=n, layer=m.group(2), x=float(m.group(3)), y=float(m.group(4)))
            if n in declared_shapes:
                size = re.search(r"-pin_size\s+\{\s*" + _NUM + r"\s+" + _NUM + r"\s*\}", line)
                if size is None:
                    raise ValueError("declared native shape has no emitted pin_size: " + n)
                pins[n].update(w=float(size.group(1)), h=float(size.group(2)))
    return list(pins.values())


def slice_expected(kd, recs):
    """plan pin records with the kit's consumed master-plan slice applied (12.7c, master_slice.kit_slice_placements):
    slice-fixed pins (core clock entry, bound M7 entry pins) sit where the slice says; a kit without a slice: recs."""
    import master_slice as MS
    over = MS.kit_slice_placements(kd)
    if not over:
        return list(recs)
    out = []
    for r in _kit_pins(recs if isinstance(recs, list) else dict(recs)):
        o = over.get(r["name"])
        if o:
            r = dict(r, layer=o[0], x=round(float(o[1]), 4), y=round(float(o[2]), 4))
        out.append(r)
    return out


_NETLIST_PIN_KEYS = ("dir", "direction")


def lef_pin_contract(path, module):
    """Declared core LEF pins, using the legacy generator's boundary-rect rule.

    The first non-M1 signal rectangle touching the outline defines its pin
    centre. The caller separately checks the WHOLE LEF hash, so other rectangles
    and shapes remain part of the declared contract too. Scope to the declared
    MACRO and reject malformed, missing or duplicate target/pin declarations.
    """
    import math
    if not module: raise ValueError('LEF pin contract requires the declared module')
    outline = None; macro = None; cur = layer = None; best = {}; names = set(); found = 0
    for line in Path(path).read_text().splitlines():
        t = line.split()
        if not t: continue
        if t[0] == 'MACRO':
            if macro is not None: raise ValueError('nested LEF MACRO')
            macro = t[1]
            if macro == module:
                found += 1
                if found != 1: raise ValueError('duplicate declared LEF MACRO ' + module)
            continue
        if macro != module:
            if t[:2] == ['END', macro]: macro = None
            continue
        if t[0] == 'SIZE':
            if outline is not None: raise ValueError('duplicate LEF SIZE')
            if len(t) < 4 or t[2] != 'BY': raise ValueError('malformed LEF SIZE')
            outline = [float(t[1]), float(t[3])]
            if any(not math.isfinite(x) or x <= 0 for x in outline): raise ValueError('invalid LEF SIZE')
        elif t[0] == 'PIN':
            if cur is not None or len(t) != 2 or t[1] in names: raise ValueError('malformed/duplicate LEF PIN')
            cur = t[1]; names.add(cur)
        elif cur and t[0] == 'LAYER':
            layer = t[1]
        elif cur and t[0] == 'USE' and t[1] in ('POWER', 'GROUND'):
            best[cur] = None
        elif cur and t[0] == 'RECT' and layer not in (None, 'M1') and best.get(cur, 0) is not None:
            if outline is None or len(t) < 5: raise ValueError('LEF RECT without valid SIZE/coordinates')
            x0, y0, x1, y1 = map(float, t[1:5]); w, h = outline
            if (not all(math.isfinite(x) for x in (x0,y0,x1,y1)) or x1 <= x0 or y1 <= y0
                    or x0 < -TOL or y0 < -TOL or x1 > w+TOL or y1 > h+TOL):
                raise ValueError('invalid/outside-outline LEF RECT for ' + cur)
            if min(x0,y0) <= 1e-6 or x1 >= w-1e-6 or y1 >= h-1e-6:
                best.setdefault(cur, (layer, round((x0+x1)/2,4), round((y0+y1)/2,4)))
        elif t[:1] == ['END'] and cur and t[1:2] == [cur]:
            if cur not in best: raise ValueError('LEF pin has no boundary rectangle: ' + cur)
            cur = layer = None
        elif t[:2] == ['END', module]:
            if cur is not None: raise ValueError('unterminated LEF PIN ' + cur)
            macro = None
    if found != 1 or macro == module or cur is not None or outline is None:
        raise ValueError('missing/incomplete declared LEF MACRO ' + module)
    pins = [dict(name=n,layer=v[0],x=v[1],y=v[2]) for n,v in best.items() if v is not None]
    if not pins: raise ValueError('declared LEF MACRO has no signal pins')
    return outline, pins


PIN_CONTRACT_DIR = 'declared_pin_contract'


def pins_canonical(kd, plan_dir=None):
    """GATE-PINS-2: freeze.json pins_canon_sha256 recorded; the kit's placed pin set (io.tcl centres, plan form) has
    that canonical sha; a reachable plan pin file (whole-file sha = freeze pins_sha256) has it too."""
    import hashlib
    kd = Path(kd)
    err = []
    fz = kd / "freeze.json"
    if not fz.is_file():
        return ["freeze.json missing (no pin provenance)"], dict(applies=True)
    if not (kd / "io.tcl").is_file():
        return ["io.tcl missing (no placed pin set)"], dict(applies=True)
    F = json.loads(fz.read_text())
    outline = F.get("outline_um")
    if not outline:
        m = re.search(r"^\s*export\s+DIE_AREA\s*:?=\s*\S+\s+\S+\s+(\S+)\s+(\S+)", (kd / "config.mk").read_text(), re.M)
        outline = [float(m.group(1)), float(m.group(2))] if m else None
    want = F.get("pins_canon_sha256")
    kit_c = _canon(placed_pins(kd), outline)
    sliced = (kd / "master_slice.json").is_file()
    info = dict(applies=True, kit_canon=kit_c, recorded=want, plan_file=None, plan_canon=None, slice=sliced)
    if not want:
        err.append("freeze.json has no pins_canon_sha256 (GATE-PINS-2 canonical pin hash not recorded)")
    elif sliced:
        pass        # 12.7c: kit pins = recorded plan pins + slice placements, judged against the plan file below
    recorded_miss = bool(want) and not sliced and kit_c != want
    pf = F.get("pins_file")
    cands = []
    staged = F.get('pins_staged_file')
    if staged:
        parts = Path(staged).parts
        owned = (len(parts) == 1 and parts[0] not in ('.', '..')) or \
                (len(parts) == 2 and parts[0] == PIN_CONTRACT_DIR and parts[1] not in ('.', '..'))
        if not owned or F.get('pins_staged_sha256') != F.get('pins_sha256'):
            raise ValueError('invalid staged declared pin contract manifest')
        local = kd / staged
        if not local.is_file() or local.is_symlink() or (len(parts) == 2 and local.parent.is_symlink()):
            raise ValueError('staged declared pin contract is not a local regular file')
        if hashlib.sha256(local.read_bytes()).hexdigest() != F.get('pins_sha256'):
            raise ValueError('staged declared pin contract whole-file hash differs from freeze')
        cands.append(local)
    elif pf:
        cands += [kd / "plan_pins.json", kd / Path(pf).name]
        if plan_dir:
            cands.append(Path(plan_dir) / pf)
        if Path(pf).is_absolute():
            cands.append(Path(pf))
    for c in cands:
        if c.is_file() and (c.name != "pins.json" or (staged and c == local)):
            b = c.read_bytes()
            if F.get("pins_sha256") and hashlib.sha256(b).hexdigest() != F["pins_sha256"]:
                continue
            if c.suffix.lower() == '.lef':
                if not F.get('pins_sha256'):
                    raise ValueError('declared LEF contract has no frozen whole-file shape hash')
                lef_outline, doc = lef_pin_contract(c, F.get('module'))
                if outline and any(abs(float(a)-float(b)) > TOL for a,b in zip(lef_outline,outline)):
                    raise ValueError('declared LEF outline differs from frozen kit outline')
            else:
                doc = json.loads(b)
            pc = _canon(doc, outline)
            info.update(plan_file=str(c), plan_canon=pc)
            # io.tcl carries placement only (name, layer, centre): netlist direction keys of a plan pin table
            # (opentallas.core_pins.v1 "dir") are judged by the port gate, never by the placed-pin comparison
            rows = [{k: v for k, v in r.items() if k not in _NETLIST_PIN_KEYS}
                    for r in _kit_pins(doc.get("pins", []) if isinstance(doc, dict) else doc)]
            ref = _canon(rows, outline)
            info.update(plan_place_canon=ref)
            if sliced:
                ref = _canon(slice_expected(kd, rows), outline)
                info.update(plan_slice_canon=ref)
            if ref != kit_c:
                err.append(f"kit placed pins canonical sha {kit_c[:12]} != plan pin file {c.name}"
                           f"{' + master slice' if sliced else ''} {ref[:12]}")
            if want and pc != want:
                err.append(f"plan pin file {c.name} canonical sha {pc[:12]} != recorded {want[:12]}")
            break
    if sliced and info["plan_file"] is None:
        err.append("slice kit: plan pin file (freeze pins_file) not reachable -- cannot judge slice-placed pins")
    # recorded hash = the declared plan table (it may carry netlist dir keys); the kit matches it when its placement
    # equals the reachable declared table's placement form
    if recorded_miss and not (info["plan_file"] and info["plan_canon"] == want
                              and info.get("plan_place_canon") == kit_c):
        err.insert(0, f"kit placed pins (io.tcl) canonical sha {kit_c[:12]} != freeze pins_canon_sha256 {want[:12]} "
                      "(kit pin set is not the plan pin file)")
    return err, info


# ---------------------------------------------------------------------------------------------- 8 mesh vias
def mesh_vias(kd):
    kd = Path(kd)
    meshes = []
    for f in sorted(kd.glob("*.json")):
        if f.stat().st_size > 64 << 20:
            continue
        try:
            d = json.loads(f.read_text())
        except ValueError:
            continue
        if isinstance(d, dict) and isinstance(d.get("xs"), list) and isinstance(d.get("ys"), list):
            meshes.append((f, d))
    if not meshes:
        return [], dict(applies=False, reason="no clock-mesh inputs in the kit")
    import die_clock_mesh as DCM
    err = []
    for f, M in meshes:
        err += [f"{f.name}: {x}" for x in DCM.mesh_via_findings(M, kd)]
    return err, dict(applies=True, meshes=[f.name for f, _ in meshes])


# ---------------------------------------------------------------------------------------------- 9/10 macros
def _lef_sizes(kd, cfg):
    sizes = {}
    files = list((Path(kd) / "macros").glob("*.lef")) if (Path(kd) / "macros").is_dir() else []
    for w in cfg.get("ADDITIONAL_LEFS", "").split():
        f = _kfile(kd, w)
        if f is not None and f.is_file() and f not in files:
            files.append(f)
    for f in files:
        for m in re.finditer(r"^MACRO\s+(\S+)(.*?)^END\s+\1", f.read_text(errors="replace"), re.M | re.S):
            s = re.search(r"SIZE\s+" + _NUM + r"\s+BY\s+" + _NUM, m.group(2))
            if s:
                sizes[m.group(1)] = (float(s.group(1)), float(s.group(2)))
    return sizes


def _lef_metal_tops(kd, cfg):
    """{master: highest metal index carrying OBS or PIN geometry} of the kit macro LEFs (a master without any LAYER
    Mn geometry maps to 0).  S81-49/kits 11-02: clock_entry_clear judges a partition clock entry over a macro by it."""
    tops = {}
    files = list((Path(kd) / "macros").glob("*.lef")) if (Path(kd) / "macros").is_dir() else []
    for w in cfg.get("ADDITIONAL_LEFS", "").split():
        f = _kfile(kd, w)
        if f is not None and f.is_file() and f not in files:
            files.append(f)
    for f in files:
        for m in re.finditer(r"^MACRO\s+(\S+)(.*?)^END\s+\1", f.read_text(errors="replace"), re.M | re.S):
            tops[m.group(1)] = max([int(x) for x in re.findall(r"\bLAYER\s+M(\d+)\b", m.group(2))] or [0])
    return tops


def _tcl_list(s):
    """split a Tcl list (brace groups kept as one element, outer braces stripped)."""
    out, i, s = [], 0, s.strip()
    while i < len(s):
        if s[i].isspace():
            i += 1
            continue
        if s[i] == "{":
            d, j = 1, i + 1
            while j < len(s) and d:
                d += {"{": 1, "}": -1}.get(s[j], 0)
                j += 1
            out.append(s[i + 1:j - 1])
            i = j
        else:
            j = i
            while j < len(s) and not s[j].isspace():
                j += 1
            out.append(s[i:j])
            i = j
    return out


def _foreach_lists(txt):
    """[(vars, list body)] of every `foreach {v1 v2 ..} {list} {` in Tcl text."""
    out = []
    for m in re.finditer(r"foreach\s+\{([^}]*)\}\s+\{", txt):
        d, j = 1, m.end()
        while j < len(txt) and d:
            d += {"{": 1, "}": -1}.get(txt[j], 0)
            j += 1
        out.append((m.group(1).split(), txt[m.end():j - 1]))
    return out


class _MacroPlan:
    """Read the type entry once for the related geometry checks in a single preflight."""

    def __init__(self, kd, source, *, directory=True):
        self.kit = Path(kd)
        self.path = (Path(source) / "die_plan.json" if directory else Path(source)) if source else None

    @cached_property
    def type_entry(self):
        budget = self.kit / "budget.json"
        if not self.path or not self.path.is_file() or not budget.is_file():
            return None
        typ = json.loads(budget.read_text()).get("type")
        return json.loads(self.path.read_text()).get("partition_types", {}).get(typ)


def _plan_contents(kd, plan_dir, prefer_hard=False):
    """{instance: contents / hard_cores entry} of this partition kit's type (from budget.json).
    A contents entry wins unless prefer_hard, which matches the declared hard core used to judge clock entry."""
    source = plan_dir if isinstance(plan_dir, _MacroPlan) else _MacroPlan(kd, plan_dir)
    pt = source.type_entry
    if not pt:
        return None
    # DIE-KV-47-SD: a kit-only physical specialization (physical_inst/physical_master, gen_phys.content_physical_identity)
    # is placed by its physical instance name with its physical master; the logical inst keys every other entry.
    out = {}
    # AUTOBUILD-PIPE-2 (KIT-WAVE-2 00:1x, KV kv3_hg_v1 23 issues 'not a contents macro of this type'): a placed macro
    # is either a contents entry or a declared hard core (partition_types[type].hard_cores, gen place_macro by inst)
    hard, soft = list(pt.get("hard_cores") or []), list(pt.get("contents") or [])
    for e in (soft + hard if prefer_hard else hard + soft):
        if not isinstance(e, dict):
            continue
        if e.get("inst") and e.get("outline_um"):
            if e.get("physical_inst") and e.get("physical_master"):
                out[e["physical_inst"]] = dict(e, inst=e["physical_inst"], module=e["physical_master"])
            else:
                out[e["inst"]] = e
        # A logical group need not have a physical outline when its leaves do. This is the same
        # physical_parts inventory gen_phys.type_macros() places, including SRAMs inside soft logic.
        for q in e.get("physical_parts") or []:
            out[q["physical_inst"]] = dict(q, inst=q["physical_inst"], module=q["physical_master"])
    # KW-FIX-1/S81PF 11-02: gen_phys declared bound netlist paths for plan macros (kit receipt bound_macro_paths.json)
    if (Path(kd) / "bound_macro_paths.json").is_file():
        import bound_macro_paths
        out = bound_macro_paths.overlay(kd, out)
    return out


MACRO_PLAN_UNAVAILABLE = "place_macro by instance name: no plan contents (pass --plan or --plan-dir) to resolve macro masters"


def _rtl_leaf_types(scopes, mod, parts):
    """{module types} the instance path parts (below module mod) can name in the staged RTL: the same walk as
    _resolve (instances, generate labels, unnamed genblkN, escaped flat names), collecting the leaf's types."""
    insts, labels = scopes.get(mod, ({}, set()))
    for n in range(len(parts), 0, -1):
        name = ".".join(parts[:n])
        cands = insts.get(name) or (insts.get(re.sub(r"(\[[^\]]*\])+$", "", name)) if n == 1 else None)
        if not cands:
            continue
        if n == len(parts):
            return set(cands)
        out = set()
        for typ in cands:
            if typ in scopes:
                out |= _rtl_leaf_types(scopes, typ, parts[n:])
        return out
    head = re.sub(r"(\[[^\]]*\])+$", "", parts[0])
    if len(parts) > 1 and (head in labels or re.fullmatch(r"genblk\d+", head)):
        return _rtl_leaf_types(scopes, mod, parts[1:])
    return set()


_RTL_SCOPES = {}


def _rtl_scopes_cached(kd):
    """_rtl_scopes(kd), read once per kit while its staged sources are unchanged (the four macro geometry checks and
    macro_instances of one preflight share one RTL walk)."""
    srcs = sources(kd)
    cfg = Path(kd) / "config.mk"
    key = (str(Path(kd).resolve()), hashlib.sha256(cfg.read_bytes()).hexdigest() if cfg.is_file() else None,
           tuple((str(q), hashlib.sha256(q.read_bytes()).hexdigest()) if q.is_file() else (str(q),) for q in srcs))
    if key not in _RTL_SCOPES:
        if len(_RTL_SCOPES) > 64:
            _RTL_SCOPES.clear()
        _RTL_SCOPES[key] = _rtl_scopes(kd)
    return _RTL_SCOPES[key]


def _rtl_master_resolver(kd):
    """name -> (master or None, why): the LEF master of a placed instance that no plan entry names, read from the kit's
    own staged RTL (the source the netlist and ODB take the master from).  KV-PV-REBUILD 12-15: gen places the native
    pdram SRAMs of the bound RTL (u_bound.u_pdram_N.g_b[0].u_m, master ot_sram_1r1w_128x256_m1_r2c2) that no plan
    contents / hard_cores / physical_parts entry lists."""
    try:
        cache = _rtl_scopes_cached(kd)
    except (OSError, ValueError) as exc:              # an unreadable source leaves every such macro unresolved
        cache = exc

    def master(name, sizes):
        if isinstance(cache, Exception):
            return None, f"kit RTL not readable ({type(cache).__name__}: {cache})"
        scopes, top = cache
        if len(top) != 1 or top[0] not in scopes:
            return None, f"DESIGN_NAME {top} not defined by a staged source"
        flat = name.lstrip("\\")
        types = _rtl_leaf_types(scopes, top[0], flat.split("."))
        if not types and "." in flat:                 # pre-flattened netlist: one escaped flat instance name
            types = _rtl_leaf_types(scopes, top[0], [flat])
        if not types:
            return None, "no instance of that path in the kit RTL"
        lef = sorted(t for t in types if t in sizes)
        if len(lef) != 1 or len(types) != 1:
            return None, (f"RTL module {'/'.join(sorted(types))}: "
                          + ("no LEF SIZE" if not lef else "not one unique LEF master"))
        return lef[0], None
    return master


def unresolved_finding(unresolved, measured):
    """The loud line of a macro geometry check that measured only part of the placement."""
    shown = ", ".join(unresolved[:6]) + (f", ... (+{len(unresolved) - 6})" if len(unresolved) > 6 else "")
    return (f"{len(unresolved)} macro(s) unresolved, NOT measured ({measured} measured): no plan entry and no unique "
            f"RTL master with a LEF SIZE: {shown}")


def _report_unresolved(err, info, unresolved, measured, rtl_sized=()):
    """(err, info) of a check that measured `measured` macros and skipped `unresolved`: the skip is a finding (the
    check never PASSes on a partial measurement) and info states what was and was not measured.  rtl_sized: placed
    instances no plan entry names, sized from their RTL master's LEF (plan/kit drift stays visible in info)."""
    if unresolved:
        line = unresolved_finding(unresolved, measured)
        err = err if line in err else [line] + err
        info = dict(info, measured_macros=measured, unresolved_macros=list(unresolved))
    if rtl_sized:
        info = dict(info, rtl_sized_macros=list(rtl_sized),
                    rtl_sized_note="placed instances no plan contents / hard_cores / physical_parts entry names: sized "
                                   "from their RTL master's LEF SIZE (no plan outline or abut_core_edge applies)")
    return err, info


def macro_boxes(kd, plan_dir=None, sites_out=None, unresolved_out=None, rtl_sized_out=None):
    """(boxes [(name, x0, y0, x1, y1)], problem or None) from the kit's static macro placement.  sites_out (list):
    gets (master, x, y, orient) per box, in box order.  A place_macro instance that no plan entry names is sized by the
    LEF SIZE of its master in the kit RTL; one that still cannot be sized is skipped and named in unresolved_out (list,
    'inst (why)').  A caller that passes no unresolved_out gets a problem instead, so nothing is dropped silently.
    rtl_sized_out (list): 'inst -> master' of each instance sized from the RTL instead of the plan."""
    kd = Path(kd)
    cfg = _mk(kd)
    sizes = _lef_sizes(kd, cfg)
    if not sizes:
        return [], None
    mp = _kfile(kd, cfg.get("MACRO_PLACEMENT_TCL", "") or "/")
    if not cfg.get("MACRO_PLACEMENT_TCL") or mp is None or not mp.is_file():
        return None, (f"{len(sizes)} macro master(s) but no staged MACRO_PLACEMENT_TCL "
                      f"({cfg.get('MACRO_PLACEMENT_TCL')!r}): placement not static, channels/entry not checkable")
    txt = mp.read_text(errors="replace")
    boxes, unresolved = [], []
    for vars_, body in _foreach_lists(txt):
        if "master" not in vars_:
            continue
        vals = _tcl_list(body)
        n = len(vars_)
        if n == 0 or len(vals) % n:
            return None, f"{mp.name}: foreach {{{' '.join(vars_)}}} list length {len(vals)} not a multiple of {n}"
        for k in range(0, len(vals), n):
            row = dict(zip(vars_, vals[k:k + n]))
            master = row["master"]
            if master not in sizes:
                return None, f"macro {master}: no LEF SIZE"
            sites = [_tcl_list(s) for s in _tcl_list(row["sites"])] if "sites" in row else \
                [[row.get("x"), row.get("y"), row.get("orient", "R0")]]
            for i, s in enumerate(sites):
                x, y, o = float(s[0]), float(s[1]), (s[2] if len(s) > 2 else "R0")
                w, h = sizes[master]
                if o in ("R90", "R270", "MXR90", "MYR90"):
                    w, h = h, w
                if sites_out is not None:
                    sites_out.append((master, x, y, o))
                boxes.append((f"{master}#{len(boxes)}", x, y, x + w, y + h))
    pm = list(re.finditer(r"place_macro\s+-macro_name\s+(\S+)\s+-location\s+\{\s*" + _NUM + r"\s+" + _NUM +
                          r"\s*\}(?:\s+-orientation\s+(\S+))?", txt))
    if pm:
        # gen.py phys partition form: instance names at plan sites. KV-KITS-7: master + outline come from the plan's
        # partition_types[type].contents entry of that instance (plan_dir/die_plan.json, type from budget.json); a
        # staged LEF SIZE of the master must agree. Without the plan, geometry cannot be measured.
        inst = _plan_contents(kd, plan_dir)
        if inst is None:
            return None, MACRO_PLAN_UNAVAILABLE
        rtl_master = None
        for m in pm:
            name = m.group(1).strip("{}").replace("\\[", "[").replace("\\]", "]")
            x, y, o = float(m.group(2)), float(m.group(3)), (m.group(4) or "R0")
            ent = inst.get(name)
            if ent is None:
                # not a plan contents / hard core / physical_parts macro: size it from its RTL master's LEF
                rtl_master = rtl_master or _rtl_master_resolver(kd)
                master, why = rtl_master(name, sizes)
                if master is None:
                    unresolved.append(f"{name} ({why})")
                    continue
                if rtl_sized_out is not None:
                    rtl_sized_out.append(f"{name} -> {master}")
                w, h = sizes[master]
            else:
                w, h = map(float, ent["outline_um"])
                master = ent.get("module")
            if master in sizes and (abs(sizes[master][0] - w) > 1e-3 or abs(sizes[master][1] - h) > 1e-3):
                return None, f"macro {master}: LEF SIZE {sizes[master]} != plan outline {(w, h)}"
            if o in ("R90", "R270", "MXR90", "MYR90"):
                w, h = h, w
            if sites_out is not None:
                sites_out.append((master, x, y, o))
            boxes.append((f"{master}#{len(boxes)}", x, y, x + w, y + h))
    # gen_core_kit_kv --hard-children form (one block per instance): master match, setOrient, setLocation
    # [expr {round(X * $dbu) ...}] [expr {round(Y * $dbu) ...}] (KV-KITS-7: static FIRM sites, was "no macro sites parsed")
    for m in re.finditer(r'getName\] eq "(\S+)".*?\$i setOrient (\S+).*?setLocation \[expr \{round\(' + _NUM +
                         r' \* \$dbu\)[^\n]*?\[expr \{round\(' + _NUM + r' \* \$dbu\)', txt, re.S):
        master, o, x, y = m.group(1), m.group(2), float(m.group(3)), float(m.group(4))
        if master not in sizes:
            return None, f"macro {master}: no LEF SIZE"
        w, h = sizes[master]
        if o in ("R90", "R270", "MXR90", "MYR90"):
            w, h = h, w
        if sites_out is not None:
            sites_out.append((master, x, y, o))
        boxes.append((f"{master}#{len(boxes)}", x, y, x + w, y + h))
    if unresolved_out is not None:
        unresolved_out.extend(unresolved)
    if unresolved and (unresolved_out is None or not boxes):
        return None, unresolved_finding(unresolved, len(boxes))
    if not boxes:
        return None, f"{mp.name}: no macro sites parsed"
    return boxes, None


def _core(kd):
    cfg = _mk(kd)
    for k in ("CORE_AREA", "DIE_AREA"):
        v = [_num(t) for t in cfg.get(k, "").split()]
        if len(v) == 4 and None not in v:
            return v
    return None


def _clusters(boxes, a0, a1):
    """groups of boxes overlapping on axis interval (a0, a1 indices)."""
    bs = sorted(boxes, key=lambda b: b[a0])
    out = []
    for b in bs:
        if out and b[a0] < max(x[a1] for x in out[-1]) - 1e-6:
            out[-1].append(b)
        else:
            out.append([b])
    return out


def macro_channels(kd, plan_dir=None, min_um=MIN_CHANNEL_UM):
    unresolved, rtl_sized = [], []
    boxes, prob = macro_boxes(kd, plan_dir, unresolved_out=unresolved, rtl_sized_out=rtl_sized)
    if boxes == [] and prob is None:
        return [], dict(applies=False, reason="no macros")
    if prob:
        return _report_unresolved([prob], dict(applies=True), unresolved, 0)
    core = _core(kd)
    if core is None:
        return _report_unresolved(["CORE_AREA/DIE_AREA missing"], dict(applies=True), unresolved, 0, rtl_sized)
    err = []
    cols = _clusters(boxes, 1, 3)               # x-overlap clusters = macro columns
    edges = [core[0]] + [v for c in cols for v in (min(b[1] for b in c), max(b[3] for b in c))] + [core[2]]
    # DIE-KV-51 10-31 (OWNER: the shore PHY abutment is a declared plan event, not a 10.8 um channel): a plan contents /
    # hard-core entry may declare abut_core_edge ["W"|"E"]; a column of only such macros may sit EXACTLY on that core
    # edge (gap 0).  Undeclared abutment, any 0 < gap < min, or a declared side that is not the core edge still FAIL.
    abut = {}
    for e in (_plan_contents(kd, plan_dir) or {}).values():
        if e.get("abut_core_edge"):
            abut[e.get("module", e["inst"])] = set(e["abut_core_edge"])
    declared, facing_ok = [], []

    def facing_gap(a_col, b_col):
        """S81-49/kits 11-02: smallest x gap between a macro of column a_col and one of the next column b_col that
        FACE each other (y intervals overlapping or closer than min_um).  x-overlap clusters of irregular (non-grid)
        placements put macros in one column whose x extents do not face the next column's macros at all
        (S81 leaf: vn_a ends 6.48 um left of the hcpost column but 200 um away in y); a channel is judged where two
        macros face.  None: no facing pair (the boundary has no channel to judge)."""
        g = None
        for a in a_col:
            for b in b_col:
                if min(a[4], b[4]) - max(a[2], b[2]) > -min_um + 1e-6:
                    d = b[1] - a[3]
                    g = d if g is None else min(g, d)
        return g

    for i, c in enumerate(cols):
        lo, hi = min(b[1] for b in c), max(b[3] for b in c)
        wgap, egap = lo - edges[2 * i], edges[2 * i + 3] - hi
        for side, g in (("W", wgap), ("E", egap)):
            edge = (i == 0) if side == "W" else (i == len(cols) - 1)
            if edge and abs(g) <= 1e-6 and all(side in abut.get(b[0].rsplit("#", 1)[0], ()) for b in c):
                declared.append(f"column {i} {side}")
                continue
            if g < min_um - 1e-6 and not edge:
                # an interior column boundary: the channel is the gap between macros that face across it
                fg = facing_gap(cols[i - 1], c) if side == "W" else facing_gap(c, cols[i + 1])
                if fg is None or fg >= min_um - 1e-6:
                    facing_ok.append(f"column {i} {side}: extent gap {g:.3f} um, facing gap "
                                     f"{'none' if fg is None else f'{fg:.3f} um'}")
                    continue
                g = fg
            if g < min_um - 1e-6:
                err.append(f"macro column {i} x[{lo:g},{hi:g}]: {side} vertical channel {g:.3f} um < {min_um:g}")
        stack = sorted(c, key=lambda b: b[2])
        if len(stack) > 1:
            gaps = [stack[k + 1][2] - stack[k][4] for k in range(len(stack) - 1)]
            if max(gaps) < min_um - 1e-6:
                err.append(f"macro column {i}: {len(stack)} stacked macros with no interior horizontal channel "
                           f">= {min_um:g} um (largest gap {max(gaps):.3f})")
    info = dict(applies=True, macros=len(boxes), columns=len(cols), min_channel_um=min_um,
                min_channel_note="10.8 um = 2x4.32 halo + 8 rows, HBM-MU-QUAD-6 ASK pending COORD ruling")
    if declared:
        info["declared_core_edge_abutment"] = declared
    if facing_ok:
        info["boundary_judged_on_facing_macros"] = facing_ok
    return _report_unresolved(err, info, unresolved, len(boxes), rtl_sized)


def _clock_entry_access(kd, plan_dir, row, site, src, name, x, y, top):
    """Read staged LEF and emitted pin again; never trust a free-space claim."""
    from lef_clock_entry import validate_access
    contents = _plan_contents(kd, plan_dir, prefer_hard=True) or {}
    core = contents.get(row["inst"])
    access = row["clock_entry_access"]
    if core is None or core.get("clock_entry_access") != access or row.get("pin") != access.get("pin"):
        raise ValueError("entry opt-in differs from current plan/core pin")
    master, sx, sy, orient = site
    offset = core.get("track_offset_um", [0, 0])
    origin = core["origin_um"]
    if master != core["module"] or orient != core.get("orient", "R0") or any(
            abs(a-b)>1e-6 for a,b in zip((sx,sy),(origin[0]+offset[0],origin[1]+offset[1]))):
        return False  # this obstruction belongs to a different placed macro
    source = Path(kd) / src
    if not source.is_file():
        raise ValueError("entry has no actual emitted Tcl")
    shapes=[]
    for line in source.read_text().splitlines():
        m=re.match(r"^\s*place_pin\s+-pin_name\s+(\{[^}]*\}|\S+)(.*)$",line)
        if not m or m.group(1).strip("{}") != name:
            continue
        lm=re.search(r"-layer\s+(\S+)",line)
        xy=re.search(r"-location\s+\{\s*"+_NUM+r"\s+"+_NUM+r"\s*\}",line)
        wh=re.search(r"-pin_size\s+\{\s*"+_NUM+r"\s+"+_NUM+r"\s*\}",line)
        if not lm or lm.group(1)!=top or not xy or not wh:
            raise ValueError("entry lacks exact static layer/location/size")
        px,py=map(float,xy.groups()); w,h=map(float,wh.groups())
        if abs(px-x)>1e-6 or abs(py-y)>1e-6:
            raise ValueError("entry source location differs")
        shapes.append((px-w/2,py-h/2,px+w/2,py+h/2))
    if len(shapes)!=1:
        raise ValueError("entry needs exactly one emitted utility pin")
    files=list((Path(kd)/"macros").glob("*.lef"))
    for word in _mk(kd).get("ADDITIONAL_LEFS", "").split():
        f=_kfile(kd,word)
        if f and f.is_file() and f not in files: files.append(f)
    views=[f.read_text() for f in files if re.search(r"^\s*MACRO\s+"+re.escape(master)+r"\s*$",f.read_text(),re.M)]
    if len(views)!=1:
        raise ValueError("entry requires one exact staged LEF master")
    validate_access(views[0],master,access,int(top[1:]),(sx,sy,orient),shapes[0])
    # The explicit entry can occupy a previously PG-blocked track only when the
    # exact default-off parent PG clearance steps are staged AND configured.
    from clock_entry_pg import render as render_pg
    from lef_clock_entry import geometry
    pg_json=Path(kd)/"clock_entry_pg_cut.json"
    pg_tcl=Path(kd)/"clock_entry_pg_cut.tcl"
    pg6=Path(kd)/"pg_island_cut.tcl"
    if not pg_json.is_file() or not pg_tcl.is_file() or not pg6.is_file():
        raise ValueError("explicit entry missing actual parent PG clearance inputs")
    pg=json.loads(pg_json.read_text())
    if pg.get("schema")!="opentallas.clock_entry_pg_cuts.v1":
        raise ValueError("invalid parent PG clearance schema")
    expected=[dict(inst=core.get("physical_inst") or core["inst"],pin=access["pin"],layer="M7",
                   rect_um=[round(r[0]-.072,6),round(r[1]-.072,6),round(r[2]+.072,6),round(r[3]+.072,6)])
              for r in access["footprints_um"]["M7"]]
    if any(c not in pg.get("cuts",[]) for c in expected) or pg_tcl.read_text()!=render_pg(pg["cuts"]):
        raise ValueError("parent PG clearance differs from exact entry footprint/source")
    _,target,_=geometry(views[0],master,access["pin"],int(top[1:]),(sx,sy,orient))
    for layer,r in target:
        if layer==5:
            line=f"pgc_window {r[0]-.6:.4f} {r[1]-.072:.4f} {r[2]+.6:.4f} {r[3]+.072:.4f}"
            if line not in pg6.read_text():
                raise ValueError("parent M6 PG clearance differs from actual M5 pin")
    hook=_mk(kd).get("POST_PDN_TCL","")
    hookfile=_kfile(kd,hook)
    hooktext=hookfile.read_text() if hookfile and hookfile.is_file() else ""
    if not all(hook=="/work/"+n or "source /work/"+n in hooktext
               for n in ("pg_island_cut.tcl","clock_entry_pg_cut.tcl")):
        raise ValueError("parent PG clearance files not configured after pdngen")
    return True


def clock_entry_clear(kd, plan_dir=None, entries=None):
    sites, unresolved, rtl_sized = [], [], []
    boxes, prob = macro_boxes(kd, plan_dir, sites_out=sites, unresolved_out=unresolved, rtl_sized_out=rtl_sized)
    if boxes == [] and prob is None:
        return [], dict(applies=False, reason="no macros")
    if prob:
        return _report_unresolved([prob], dict(applies=True), unresolved, 0)
    bud = partition_budget(kd) or {}
    geometry = clock_pin_geometry(kd)[1] if entries is None or bud else {}
    pts = list(geometry.get("entries", []) if entries is None else entries)
    ms = Path(kd) / "master_slice.json"
    if ms.is_file():
        for isl in json.loads(ms.read_text()).get("islands", []) or []:
            cp = isl.get("clock_pin")
            if cp and cp.get("xy_um"):
                pts.append(("master_slice.json", isl.get("name"), *map(float, cp["xy_um"])))
    if not pts:
        return _report_unresolved(["no clock entry coordinates found"], dict(applies=True), unresolved, len(boxes),
                                  rtl_sized)
    # S81-49/kits 11-02 (12.3 v5.0 early core taps): a gen_phys partition's early core tap port (budget.json
    # clock.core_taps) is the die clock's drop onto ONE hard-core clock pin.  Over a macro whose LEF has no OBS/PIN
    # metal on the partition entry layer (budget signal_max, M7) nor the via layer below it (M6), the entry is a
    # plain via stack through free metal (S81 vsw: M5 interior pin, OBS M1-M5) -> legal, recorded in info.  Any
    # other entry over a macro, or a core tap over a macro that obstructs M6/M7, still FAILs.
    core_taps = [row for row in ((bud.get("clock") or {}).get("core_taps") or []) if isinstance(row, dict)]
    core_ports = {row.get("port") for row in core_taps}
    fallback, layer_error = _physical_clock_layer(bud)
    tops = _lef_metal_tops(kd, _mk(kd)) if core_ports else {}
    access_rows = {row["port"]: row for row in core_taps if row.get("clock_entry_access")}
    layers, layer_mismatch = {}, {}
    for source, port, actual, declared in geometry.get("entry_layers", []):
        identity = source, port
        if not _metal_layer(actual) or actual != declared:
            layer_mismatch[identity] = f"{source}: clock entry {port} emits {actual}, expected {declared}"
        else:
            layers[identity] = actual
    err, through = ([layer_error] if layer_error else []), []
    for src, name, x, y in pts:
        identity = src, name
        if identity in layer_mismatch:
            err.append(layer_mismatch[identity])
            continue
        top = layers.get(identity, fallback)
        for index, b in enumerate(boxes):
            if b[1] - 1e-6 <= x <= b[3] + 1e-6 and b[2] - 1e-6 <= y <= b[4] + 1e-6:
                master = b[0].rsplit("#", 1)[0]
                if name in access_rows and not layer_error and _metal_layer(top):
                    try:
                        if _clock_entry_access(kd, plan_dir, access_rows[name], sites[index], src, name, x, y, top):
                            through.append(f"{name} over {b[0]} (explicit actual LEF entry geometry; route/DRC still required)")
                            continue
                    except (ValueError, OSError, KeyError, TypeError, AttributeError, IndexError) as exc:
                        err.append(f"{src}: clock entry {name} actual-LEF access rejected: {exc}")
                if (not layer_error and name in core_ports and master in tops and _metal_layer(top)
                        and tops[master] < int(top[1:]) - 1):
                    through.append(f"{name} over {b[0]} (macro metal <= M{tops[master]}, entry {top})")
                    continue
                err.append(f"{src}: clock entry {name} ({x:g}, {y:g}) over macro {b[0]} {[round(v, 3) for v in b[1:]]}")
    info = dict(applies=True, entries=len(pts), macros=len(boxes))
    if through:
        info["core_tap_via_stack_over_macro"] = list(dict.fromkeys(through))
    return _report_unresolved(list(dict.fromkeys(err)), info, unresolved, len(boxes), rtl_sized)


def _island_rects(kd):
    """Only explicit island reservations, never generic tree-cell placement bounds."""
    kd = Path(kd)
    rects = []
    p = kd / "island_ft.json"
    if p.is_file():
        rects.extend(a["rect_um"] for a in json.loads(p.read_text()).get("arcs", []))
    ms = kd / "master_slice.json"
    if ms.is_file():
        sl = json.loads(ms.read_text())
        islands = (sl.get("pushdown") or {}).get("islands", [])
        if islands:
            if sl.get("schema") != "opentallas.master_plan_slice.v1":
                raise ValueError("pushdown islands require a typed master slice")
            cp = kd / "core_infra_plan.json"
            if not cp.is_file():
                raise ValueError("pushdown islands lack compiled core_infra_plan.json")
            cells = json.loads(cp.read_text()).get("cells", [])
            names = set()
            for island in islands:
                name = island.get("name")
                if not isinstance(name, str) or not name or name in names:
                    raise ValueError("pushdown islands require unique nonempty names")
                names.add(name)
                rect = island["rect_um"]
                # The compiled reservation must actually be installed. Do not treat
                # arbitrary cells' full-core placement bounds as reserved islands.
                if not any(c.get("rect_um") == rect for c in cells):
                    raise ValueError(f"pushdown island {name} has no matching compiled reservation")
                rects.append(rect)
    unique = []
    for rect in rects:
        if not isinstance(rect, (list, tuple)) or len(rect) != 4 or any(
                type(v) not in (int, float) or not math.isfinite(v) for v in rect):
            raise ValueError("island rectangle needs four finite numeric coordinates")
        r = list(map(float, rect))
        if not (r[0] < r[2] and r[1] < r[3]):
            raise ValueError("island rectangle must be ordered")
        if r not in unique:
            unique.append(r)
    return unique


def island_macro_clear(kd, plan_dir=None):
    """COORD 10-27 (KV-CORES-R9): no macro or macro halo over a plan clock island.  Static macro sites: every
    MACRO_PLACE_HALO-grown macro box clear of every declared island reservation.  rtl_macro_placer: the island_macro_guard hooks
    (PRE_MACRO_PLACE blockages + PRE_TAPCELL check) staged with every island rect."""
    kd = Path(kd)
    cfg = _mk(kd)
    isl = _island_rects(kd)
    if not isl or not _lef_sizes(kd, cfg):
        return [], dict(applies=False, reason="no island reservations" if not isl else "no macros")
    halo = max([_num(t) or 0.0 for t in cfg.get("MACRO_PLACE_HALO", "0").split()] or [0.0])
    err = []
    # MACRO-PLACE-PLAN-FIDELITY 12-15: run_all hands the plan through, so a place_macro-by-instance kit resolves its masters
    # here exactly as the macro geometry checks do (was macro_boxes(kd): MACRO_PLAN_UNAVAILABLE even with a plan)
    boxes, prob = macro_boxes(kd, plan_dir) if cfg.get("MACRO_PLACEMENT_TCL") else (None, "rtlmp")
    if boxes:
        for b in boxes:
            g = (b[1] - halo, b[2] - halo, b[3] + halo, b[4] + halo)
            for r in isl:
                if g[0] < r[2] - TOL and r[0] < g[2] - TOL and g[1] < r[3] - TOL and r[1] < g[3] - TOL:
                    err.append(f"macro {b[0]} {[round(v, 3) for v in b[1:]]} + halo {halo:g} over island rect {r}")
        return err, dict(applies=True, mode="static", macros=len(boxes), islands=len(isl), halo_um=halo)
    if prob != "rtlmp":
        return [prob], dict(applies=True)
    gj = kd / "island_macro_guard.json"
    if cfg.get("PRE_MACRO_PLACE_TCL") != "/work/island_macro_guard_pre.tcl" or \
            cfg.get("PRE_TAPCELL_TCL") != "/work/island_macro_guard_post.tcl" or not gj.is_file() or \
            not (kd / "island_macro_guard_pre.tcl").is_file() or not (kd / "island_macro_guard_post.tcl").is_file():
        return [f"{len(isl)} island rect(s), macros placed by rtl_macro_placer, but no island_macro_guard "
                "(PRE_MACRO_PLACE_TCL/PRE_TAPCELL_TCL) staged"], dict(applies=True, mode="rtlmp")
    g = json.loads(gj.read_text())
    have = [[float(v) for v in r] for r in g.get("rects_um", [])]
    for r in isl:
        if not any(all(abs(a - b) < TOL for a, b in zip(r, h)) for h in have):
            err.append(f"island rect {r} not in island_macro_guard.json")
    if float(g.get("halo_um", 0)) + TOL < halo:
        err.append(f"guard halo {g.get('halo_um')} < MACRO_PLACE_HALO {halo:g}")
    return err, dict(applies=True, mode="rtlmp+guard", islands=len(isl), halo_um=halo)


# ------------------------------------------------------------------------------------- plan fidelity (report-only)
# MACRO-PLACE-PLAN-FIDELITY 12-15 (COORD; lane PLACE-COLLAPSE-1215; OWNER: no new blocking gates).  7.6% of the fleet's
# plan-carrying kits were re-placed in place after kit_plan.json was copied (macro_place.tcl rewritten, every move
# receipt empty), so the plan they carry no longer describes them; 42 kits have a DIE_AREA their plan's outline_um does
# not have.  Both rows only REPORT: they are not TOOL_FAIL_CHECKS (never a kit issue) and not MACRO_GEOMETRY_CHECKS
# (never the macro_geometry verdict published_place_ready.claim_private reads).
KIT_PLAN_FILE = "kit_plan.json"
# the most gen_phys moves a site off plan origin + track_offset without a macro_moves.json row:
# macro_grid_snap.SNAP_MAX_UM (4.32, x and y) + pinband_site.MAX_DY (4.32, y only)
PLAN_ENVELOPE_UM = 8.64
PLAN_MTIME_SLACK_S = 1.0
PLAN_REPORT_CHECKS = ("plan_fidelity", "plan_frame")
_PLACE_MACRO = re.compile(r"place_macro\s+-macro_name\s+(\S+)\s+-location\s+\{\s*" + _NUM + r"\s+" + _NUM + r"\s*\}")


def _report_plan(kd, plan_dir):
    """the plan a report row compares against: the run's plan (a _MacroPlan, a plan dir holding die_plan.json, or a plan
    file) when it has this kit's type, else the kit's own kit_plan.json."""
    kd = Path(kd)
    if isinstance(plan_dir, _MacroPlan):
        source = plan_dir
    elif plan_dir:
        source = _MacroPlan(kd, plan_dir, directory=not Path(plan_dir).is_file())
    else:
        source = None
    if source is not None and source.path and source.type_entry:
        return source
    return _MacroPlan(kd, kd / KIT_PLAN_FILE, directory=False)


def _is_kit_plan(kd, source):
    try:
        return source.path is not None and source.path.resolve() == (Path(kd) / KIT_PLAN_FILE).resolve()
    except OSError:
        return False


def _macro_moves(kd):
    p = Path(kd) / "macro_moves.json"
    try:
        doc = json.loads(p.read_text()) if p.is_file() else {}
    except ValueError:
        return {}
    return doc if isinstance(doc, dict) else {}


def plan_fidelity(kd, plan_dir=None, envelope_um=PLAN_ENVELOPE_UM):
    """REPORT-ONLY.  One finding when macro_place.tcl is newer than the kit's kit_plan.json, and one per place_macro
    site farther than envelope_um (either axis) from its plan origin_um + track_offset_um, or from its macro_moves.json
    row when it has one.  Sites the plan does not name (e.g. kit_dly_ram pad-delay RAMs) are counted, not judged."""
    kd = Path(kd)
    cfg = _mk(kd)
    mp = _kfile(kd, cfg.get("MACRO_PLACEMENT_TCL", "") or "/")
    if not cfg.get("MACRO_PLACEMENT_TCL") or mp is None or not mp.is_file():
        return [], dict(applies=False, reason="no static macro placement")
    err = []
    info = dict(applies=True, report_only=True, envelope_um=envelope_um)
    source = _report_plan(kd, plan_dir)
    info["plan"] = str(source.path) if source.path else None
    kp = kd / KIT_PLAN_FILE
    # only when the kit is judged against its own copy: kit_wave's gen preflight (--plan-dir) runs before it refreshes
    # kit_plan.json, so a regenerated kit dir still holds the previous copy at that point
    if _is_kit_plan(kd, source) and kp.is_file():
        newer = mp.stat().st_mtime - kp.stat().st_mtime
        info["macro_place_newer_than_kit_plan_s"] = round(newer, 1)
        if newer > PLAN_MTIME_SLACK_S:
            err.append(f"{mp.name} rewritten {newer / 3600:.1f} h after {KIT_PLAN_FILE} was copied: the kit plan may "
                       "not describe this placement")
    sites = [(m.group(1).strip("{}").replace("\\[", "[").replace("\\]", "]"), float(m.group(2)), float(m.group(3)))
             for m in _PLACE_MACRO.finditer(mp.read_text(errors="replace"))]
    # gen_phys.type_macros places a hard_cores entry at its own site and skips a contents entry of the same inst
    entries = _plan_contents(kd, source, prefer_hard=True) if sites else None
    if not sites or entries is None:
        info["reason"] = "no place_macro-by-instance sites" if not sites else "no plan contents for this kit type"
        info["applies"] = bool(err)
        return err, info
    moves = _macro_moves(kd)
    off, unknown, compared = [], [], 0
    for name, x, y in sites:
        ent = entries.get(name)
        if ent is None or not ent.get("origin_um"):
            unknown.append(name)
            continue
        mv = moves.get(name) or moves.get(ent.get("inst"))
        if isinstance(mv, dict) and "x" in mv and "y" in mv:
            ex, ey, basis = float(mv["x"]), float(mv["y"]), "macro_moves.json"
        else:
            ox, oy = (ent.get("track_offset_um") or [0.0, 0.0])[:2]
            ex, ey, basis = float(ent["origin_um"][0]) + ox, float(ent["origin_um"][1]) + oy, "plan"
        compared += 1
        dx, dy = x - ex, y - ey
        if max(abs(dx), abs(dy)) > envelope_um + 1e-6:
            off.append((max(abs(dx), abs(dy)), name, x, y, ex, ey, basis))
    for d, name, x, y, ex, ey, basis in off:
        why = "no macro_moves.json row" if basis == "plan" else "its macro_moves.json row does not explain it"
        err.append(f"place_macro {name} at ({x:g}, {y:g}) is {d:.3f} um off its {basis} site ({ex:.4f}, {ey:.4f}): "
                   f"beyond the {envelope_um:g} um generator envelope, {why}")
    info.update(sites=len(sites), compared=compared, off_plan=len(off),
                max_off_um=round(max((o[0] for o in off), default=0.0), 4))
    if unknown:
        info.update(not_in_plan=len(unknown), not_in_plan_sample=unknown[:5])
    return err, info


def plan_frame(kd, plan_dir=None):
    """REPORT-ONLY: config.mk DIE_AREA extent vs the plan's partition_types[type].outline_um."""
    kd = Path(kd)
    v = [_num(t) for t in _mk(kd).get("DIE_AREA", "").split()]
    if len(v) != 4 or None in v:
        return [], dict(applies=False, reason="no DIE_AREA")
    source = _report_plan(kd, plan_dir)
    pt = source.type_entry
    outline = (pt or {}).get("outline_um")
    if not outline or len(outline) < 2:
        return [], dict(applies=False, reason="no plan outline_um for this kit type")
    w, h = v[2] - v[0], v[3] - v[1]
    info = dict(applies=True, report_only=True, die_area_um=[round(w, 4), round(h, 4)],
                plan_outline_um=[float(outline[0]), float(outline[1])], plan=str(source.path))
    if abs(w - float(outline[0])) > TOL or abs(h - float(outline[1])) > TOL:
        return [f"DIE_AREA {w:g} x {h:g} um != plan outline_um {float(outline[0]):g} x {float(outline[1]):g} um "
                f"({source.path.name})"], info
    return [], info


# ------------------------------------------------------------------------------------------- 12 macro pin grid
# ASAP7 tech LEF (asap7_tech_1x_201209.lef) preferred direction, PITCH and min WIDTH per routing layer, and the
# platform make_tracks offsets (platforms/asap7/openRoad/make_tracks.tcl) used when the kit stages none.
TECH_LAYERS = {"M2": ("H", 0.036, 0.018), "M3": ("V", 0.036, 0.018), "M4": ("H", 0.048, 0.024),
               "M5": ("V", 0.048, 0.024), "M6": ("H", 0.064, 0.032), "M7": ("V", 0.064, 0.032),
               "M8": ("H", 0.080, 0.040), "M9": ("V", 0.080, 0.040)}
PLATFORM_TRACK_OFFSETS = {"M2": (0.045, 0.081), "M3": (0.009,), "M4": (0.012,), "M5": (0.012,), "M6": (0.016,),
                          "M7": (0.016,), "M8": (0.116,), "M9": (0.116,)}
GRID_TOL = 0.0005


def _kit_tracks(kd, cfg):
    """{layer: (dir, pitch, width, (offsets...))} preferred-direction tracks: kit make_tracks if staged, else platform."""
    offs = {k: tuple(v) for k, v in PLATFORM_TRACK_OFFSETS.items()}
    src = "platform"
    f = _kfile(kd, cfg.get("MAKE_TRACKS", "") or "/")
    if cfg.get("MAKE_TRACKS") and f is not None and f.is_file():
        src = f.name
        kit = {}
        for line in f.read_text(errors="replace").splitlines():
            m = re.match(r"\s*make_tracks\s+(M\d)\s+(.*)$", line)
            if not m or m.group(1) not in TECH_LAYERS:
                continue
            d = TECH_LAYERS[m.group(1)][0]
            o = re.search(r"-" + ("y" if d == "H" else "x") + r"_offset\s+" + _NUM, m.group(2))
            pt = re.search(r"-" + ("y" if d == "H" else "x") + r"_pitch\s+" + _NUM, m.group(2))
            if o and pt and abs(float(pt.group(1)) - TECH_LAYERS[m.group(1)][1]) <= TOL:
                kit.setdefault(m.group(1), []).append(float(o.group(1)))
        offs.update({k: tuple(v) for k, v in kit.items()})
    return {k: (d, p, w, offs[k]) for k, (d, p, w) in TECH_LAYERS.items() if k in offs}, src


def _lef_pins(kd, cfg, *, rectangular_only=False):
    """{master: [(pin, layer, x0, y0, x1, y1)]} signal pin port rects (macro frame) of the kit's macro LEFs."""
    files = list((Path(kd) / "macros").glob("*.lef")) if (Path(kd) / "macros").is_dir() else []
    for w in cfg.get("ADDITIONAL_LEFS", "").split():
        f = _kfile(kd, w)
        if f is not None and f.is_file() and f not in files:
            files.append(f)
    out = {}
    boundaries = re.compile(r"^[ \t]*(MACRO|PIN|END)[ \t]+(\S+)[ \t]*(?:;[ \t]*)?(?:#[^\n]*)?$", re.M)
    for f in files:
        text = f.read_text(errors="replace")
        macro = pin = None
        for heading in boundaries.finditer(text):
            kind, name = heading.groups()
            if kind == "END" and name not in (pin, macro):
                name = name.removesuffix(";")
            if kind == "MACRO":
                macro, rows, pin = name, [], None
            elif macro is None:
                continue
            elif kind == "PIN":
                pin, start = name, heading.end()
            elif name == pin:
                body = text[start:heading.start()]
                pin = None
                if re.search(r"\bUSE\s+(POWER|GROUND)\b", body):
                    continue
                if rectangular_only and re.search(r"\b(?:PATH|POLYGON|VIA)\s", body):
                    continue
                layer = None
                for tok in re.finditer(r"LAYER\s+(\S+)\s*;|RECT\s+" + r"\s+".join([_NUM] * 4), body):
                    if tok.group(1):
                        layer = tok.group(1)
                    elif layer:
                        x0, y0, x1, y1 = (float(tok.group(i)) for i in range(2, 6))
                        rows.append((name, layer, min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)))
            elif name == macro:
                out.setdefault(macro, []).extend(rows)
                macro = pin = None
            else:
                # An unmatched named END invalidates the current pin. Bare
                # PORT endings are not boundaries and stay inside the record.
                pin = None
    return out


def _place_rect(r, x, y, o, w, h):
    """macro-frame rect -> die rect for DEF orientation o (w, h = LEF SIZE)."""
    x0, y0, x1, y1 = r
    f = {"R0": lambda a, b: (a, b), "MX": lambda a, b: (a, h - b), "MY": lambda a, b: (w - a, b),
         "R180": lambda a, b: (w - a, h - b), "R90": lambda a, b: (h - b, a), "R270": lambda a, b: (b, w - a),
         "MXR90": lambda a, b: (b, a), "MYR90": lambda a, b: (h - b, w - a)}.get(o)
    if f is None:
        raise ValueError(f"orientation {o}")
    (ax, ay), (bx, by) = f(x0, y0), f(x1, y1)
    return x + min(ax, bx), y + min(ay, by), x + max(ax, bx), y + max(ay, by)


ABUT_TOL_UM = 0.001


def abut_rect(pin, box, tol=ABUT_TOL_UM):
    """PAD-ABUT-SITE 12-19 (KV-HUBC kv3_hub_C ODB-0420): the die pin of a pads[].macro_pin.abut pad sits OUTSIDE its macro,
    abutting the macro pin.  pin = the placed macro pin rect, box = the placed macro rect (same frame).  -> the pin rect
    shifted outward by its own width (W / E edge) or height (S / N edge).  The pin must touch exactly one macro edge.
    Why: a die pin coincident with the macro pin makes pad_abut_wire.tcl draw p0 -> p0 + width, which leaves both pin
    boxes, so pad_abut_strip.tcl keeps it and OpenRCX stops ("tmg_conn::detachTilePins: tilepin inside iterm").  An
    abutting pin gives a centre-to-centre segment inside the two boxes, which the strip removes before extraction."""
    x0, y0, x1, y1 = pin
    bx0, by0, bx1, by1 = box
    w, h = x1 - x0, y1 - y0
    edges = [e for e, hit in (("W", abs(x0 - bx0) <= tol), ("E", abs(x1 - bx1) <= tol),
                              ("S", abs(y0 - by0) <= tol), ("N", abs(y1 - by1) <= tol)) if hit]
    if len(edges) != 1:
        raise ValueError(f"abut pad pin {tuple(round(v, 4) for v in pin)} touches {len(edges)} edge(s) {edges} of its macro "
                         f"{tuple(round(v, 4) for v in box)}: an abutting die pin needs a macro pin on exactly one edge")
    dx, dy = {"W": (-w, 0.0), "E": (w, 0.0), "S": (0.0, -h), "N": (0.0, h)}[edges[0]]
    return x0 + dx, y0 + dy, x1 + dx, y1 + dy


def abut_landing_problem(box, outline, macro_rects, tol=ABUT_TOL_UM):
    """PAD-ABUT-SITE 12-19 (review #370 S1): where an abutting die pin box lands.  -> a refusal text, or None when the box
    lies inside the type outline (0, 0)-(W, H) and overlaps no placed macro rect (touching its own macro is the point,
    so only a positive-area overlap counts).  outline = (W, H); macro_rects = [(name, x0, y0, x1, y1)] in the same frame."""
    x0, y0, x1, y1 = box
    W, H = outline
    if x0 < -tol or y0 < -tol or x1 > W + tol or y1 > H + tol:
        return (f"abut die pin {tuple(round(v, 4) for v in box)} lands outside the type outline (0, 0)-({W:g}, {H:g}): "
                f"its macro pin faces the outline edge, so there is no outside to abut from")
    for name, a0, b0, a1, b1 in macro_rects:
        if x0 < a1 - tol and a0 < x1 - tol and y0 < b1 - tol and b0 < y1 - tol:
            return (f"abut die pin {tuple(round(v, 4) for v in box)} lands inside placed macro {name} "
                    f"({a0:g}, {b0:g})-({a1:g}, {b1:g}): a neighbour covers the abutting site")
    return None


def macro_pin_grid(kd, plan_dir=None):
    kd = Path(kd)
    cfg = _mk(kd)
    sites, unresolved, rtl_sized = [], [], []
    boxes, problem = macro_boxes(kd, plan_dir, sites_out=sites, unresolved_out=unresolved, rtl_sized_out=rtl_sized)
    if problem:
        return _report_unresolved([problem], dict(applies=True), unresolved, 0)
    if not boxes:
        return [], dict(applies=False)
    tracks, src = _kit_tracks(kd, cfg)
    pins, sizes = _lef_pins(kd, cfg), _lef_sizes(kd, cfg)
    err, n_pins, worst = [], 0, 0.0
    for k, (master, x, y, o) in enumerate(sites):
        off, first = 0, None
        for name, layer, *r in pins.get(master, []):
            if layer not in tracks:
                continue
            d, pitch, width, offsets = tracks[layer]
            X0, Y0, X1, Y1 = _place_rect(r, x, y, o, *sizes[master])
            lo, hi = (Y0, Y1) if d == "H" else (X0, X1)
            n_pins += 1
            ok, miss = False, None
            for of in offsets:
                c = (lo + hi) / 2.0
                t = of + round((c - of) / pitch) * pitch
                for tt in (t - pitch, t, t + pitch):
                    if lo + width / 2.0 - GRID_TOL <= tt <= hi - width / 2.0 + GRID_TOL:
                        ok = True
                miss = abs(c - t) if miss is None else min(miss, abs(c - t))
            if not ok:
                off += 1
                worst = max(worst, miss)
                first = first or f"{name} {layer} centre {round((lo + hi) / 2, 4)} is {miss * 1000:.1f} nm off the track"
        if off:
            err.append(f"macro {master}#{k} at ({x:g}, {y:g}) {o}: {off} signal pin(s) off the {src} track grid "
                       f"({first})")
    return _report_unresolved(err, dict(applies=True, macros=len(sites), pins=n_pins, tracks=src,
                                        worst_off_nm=round(worst * 1000, 1)), unresolved, len(boxes), rtl_sized)


def _rect_covered(rect, blockers):
    """Whether same-layer rectangles completely cover a rectangular pin shape."""
    x0, y0, x1, y1 = rect
    clips = [(max(x0, a), max(y0, b), min(x1, c), min(y1, d))
             for a, b, c, d in blockers if a < x1 and x0 < c and b < y1 and y0 < d]
    if not clips:
        return False
    cuts = sorted({x0, x1} | {x for a, _, c, _ in clips for x in (a, c)})
    for left, right in zip(cuts, cuts[1:]):
        if right - left <= 1e-6:
            continue
        covered = y0
        for bottom, top in sorted((b, d) for a, b, c, d in clips if a <= left and right <= c):
            if bottom > covered + 1e-6:
                break
            covered = max(top, covered)
        if covered < y1 - 1e-6:
            return False
    return True


def reserved_macro_pin_access(kd, plan_dir=None):
    """Find macro signal pins fully covered by generated hard routing reservations."""
    kd = Path(kd)
    reserved = kd / "reserved_sites.tcl"
    if not reserved.is_file():
        return [], dict(applies=False)
    # Read only the literal dbObstruction records emitted by gen_phys.route_obstruction_lines
    # after pin cuts and snap. Placement blockages do not obstruct pin routing.
    coord = r"\[expr \{round\(" + _NUM + r"\*\$rs_u\)\}\]"
    pattern = (r"^\s*odb::dbObstruction_create \$rs_b \[\[ord::get_db_tech\] findLayer (\S+)\] "
               + " ".join([coord] * 4) + r"[ \t]*$")
    by_layer = {}
    for layer, *rect in re.findall(pattern, reserved.read_text(), re.M):
        by_layer.setdefault(layer, []).append(tuple(map(float, rect)))
    if not by_layer:
        return [], dict(applies=False)
    sites, unresolved, rtl_sized = [], [], []
    boxes, problem = macro_boxes(kd, plan_dir, sites_out=sites, unresolved_out=unresolved, rtl_sized_out=rtl_sized)
    if problem:
        return _report_unresolved([problem], dict(applies=True), unresolved, 0)
    if not boxes:
        return [], dict(applies=False)
    cfg = _mk(kd)
    pins, sizes = _lef_pins(kd, cfg, rectangular_only=True), _lef_sizes(kd, cfg)
    errors, blocked_count = [], 0
    for k, (master, x, y, o) in enumerate(sites):
        shapes = {}
        for name, layer, *rect in pins.get(master, []):
            shapes.setdefault(name, []).append((layer, rect))
        blocked = [name for name, ports in shapes.items() if all(
            layer in by_layer and _rect_covered(_place_rect(rect, x, y, o, *sizes[master]), by_layer[layer])
            for layer, rect in ports)]
        if blocked:
            blocked_count += len(blocked)
            errors.append(f"macro {master}#{k} at ({x:g}, {y:g}) {o}: {len(blocked)} signal pin(s) fully covered "
                          f"by routing reservations ({', '.join(blocked[:4])})")
    return _report_unresolved(errors, dict(applies=True, macros=len(sites), blocked_pins=blocked_count),
                              unresolved, len(boxes), rtl_sized)


# ---------------------------------------------------------------------------------------------- 13 macro instances
# HBM-CORES-KITS-3 10-28 (measured failure, COORD 19:53): the qcore_r13 kit _k3mp5 placed u_fcore.u_fcore.u_red.m{a,b}
# (face-shell prefix twice); the netlist has u_fcore.u_red.m{a,b}, so place_macro could not find them, yet every
# preflight item PASSed and the run was found only after synthesis.  Static RTL walk: each instance path named in the
# static macro placement must resolve from DESIGN_NAME, one component at a time, to an instance (or a generate block
# label, which keeps the scope) of the current module, and its last component must be an instance of the placed
# master.  Fail closed: a path that cannot be resolved is a FAIL.
_GEN_LABEL = re.compile(r"\bbegin\s*:\s*([A-Za-z_][\w$]*)")
_INST_HEAD = re.compile(r"(?<![\w$.`'])([A-Za-z_][\w$]*)\s*(#\s*\()?")
_INST_NAME = re.compile(r"\s*([A-Za-z_][\w$]*|\\\S+)\s*(?:\[[^\]]*\]\s*)*[(`]")


_DEFINE = re.compile(r"`(?:define|OT_KC_DEFINE)[ \t]+([A-Za-z_]\w*)(\([^)]*\))?((?:[^\n\\]|\\.)*)", re.S)
_MACRO_USE = re.compile(r"`([A-Za-z_]\w*)")
_DIRECTIVES = {"define", "undef", "ifdef", "ifndef", "elsif", "else", "endif", "include", "timescale", "default_nettype",
               "resetall", "celldefine", "endcelldefine", "line", "pragma", "begin_keywords", "end_keywords",
               "unconnected_drive", "nounconnected_drive", "undefineall"}


def _macro_defs(text):
    """{name: (params or None, body)} of the `define lines in text (line continuations joined)."""
    out = {}
    for m in _DEFINE.finditer(text):
        params = [a.strip() for a in m.group(2)[1:-1].split(",")] if m.group(2) else None
        out[m.group(1)] = (params, re.sub(r"\\\n", "\n", m.group(3)))
    return out


def _expand_macros(text, defs, rounds=6):
    """text with user `NAME / `NAME(args) uses expanded (`` token pasting); `define lines removed first.  Enough to
    see instance names made by macros (S81 HEAD `OT_S81HD_EA(Q) -> u_eA``Q)."""
    text = _DEFINE.sub(" ", text)
    for _ in range(rounds):
        out, pos, changed = [], 0, False
        for m in _MACRO_USE.finditer(text):
            if m.start() < pos or m.group(1) in _DIRECTIVES or m.group(1) not in defs:
                continue
            params, body = defs[m.group(1)]
            end = m.end()
            if params is not None:
                j = end
                while j < len(text) and text[j] in " \t\n":
                    j += 1
                if j >= len(text) or text[j] != "(":
                    continue
                d, k, args, a0 = 1, j + 1, [], j + 1
                while k < len(text) and d:
                    c = text[k]
                    if c in "([{":
                        d += 1
                    elif c in ")]}":
                        d -= 1
                    elif c == "," and d == 1:
                        args.append(text[a0:k])
                        a0 = k + 1
                    k += 1
                args.append(text[a0:k - 1])
                end = k
                for name, val in zip(params, args):
                    body = re.sub(r"(?<![\w$])" + re.escape(name.split("=")[0].strip()) + r"(?![\w$])",
                                  lambda _m, v=val.strip(): v, body)
            out.append(text[pos:m.start()])
            out.append(" " + body.replace("``", "") + " ")
            pos, changed = end, True
        out.append(text[pos:])
        text = "".join(out)
        if not changed:
            break
    return text


def _rtl_scopes(kd):
    """{module: ({instance name: {module types}}, {generate block labels})} of the kit's staged sources, read as the
    flow reads them (SYNTHESIS + VERILOG_DEFINES `ifdef branches, user macros expanded).  Every generate branch counts
    (an instance name may have one type per branch)."""
    import kit_preflight as KP
    import rtl_lint
    cfg = rtl_lint.config(Path(kd))
    defines = {"SYNTHESIS"} | {re.sub(r"^-D", "", v).split("=")[0] for v in cfg.get("VERILOG_DEFINES", [])}
    texts, defs = [], {}
    for p in sources(kd):
        if p.is_file():
            # _preprocess consumes "`define NAME" (it tracks the name for `ifdef); a copy of the directive under
            # another spelling keeps the live branch's macro body for _macro_defs.
            raw = re.sub(r"`define([ \t]+)([A-Za-z_]\w*)", r"`define\1\2 `OT_KC_DEFINE\1\2",
                         KP._strip_src(p.read_text(errors="replace")))
            text = KP._strip_src(KP._preprocess(raw, set(defines)))
            defs.update(_macro_defs(text))
            texts.append(text)
    out = {}
    for text in texts:
        text = _expand_macros(text, defs)
        for mm in KP._MODSPAN.finditer(text):
            body, insts = mm.group(2), {}
            pos = 0
            while True:
                m = _INST_HEAD.search(body, pos)
                if not m:
                    break
                pos, typ = m.end(), m.group(1)
                if typ in KP._SV_WORDS:
                    continue
                if m.group(2):                       # skip the balanced #( ... ) parameter list
                    d, j = 1, m.end()
                    while j < len(body) and d:
                        d += {"(": 1, ")": -1}.get(body[j], 0)
                        j += 1
                    pos = j
                n = _INST_NAME.match(body, pos)
                if n and n.group(1) not in KP._SV_WORDS:
                    insts.setdefault(n.group(1).lstrip("\\"), set()).add(typ)
            out.setdefault(mm.group(1), (insts, set(_GEN_LABEL.findall(body))))
    return out, cfg.get("DESIGN_NAME", [])


def _resolve(scopes, mod, parts, master):
    """None when parts (instance path components below module mod) resolve to an instance of master; else why not.
    An escaped flat name (\\u_c.u_b.g_w[1].u_m, pre-flattened netlist) may cover several components."""
    insts, labels = scopes.get(mod, ({}, set()))
    why = f"component {parts[0]!r} is neither an instance nor a generate block of module {mod}"
    for n in range(len(parts), 0, -1):
        name = ".".join(parts[:n])
        cands = insts.get(name) or (insts.get(re.sub(r"(\[[^\]]*\])+$", "", name)) if n == 1 else None)
        if not cands:
            continue
        if n == len(parts):
            if master is None or master in cands:
                return None
            return f"{name!r} is an instance of {'/'.join(sorted(cands))}, placed as master {master}"
        for typ in sorted(cands):
            if typ in scopes:
                sub = _resolve(scopes, typ, parts[n:], master)
                if sub is None:
                    return None
                why = sub
            else:
                why = f"component {name!r} is an instance of {typ}, which no staged source defines"
        return why
    head = re.sub(r"(\[[^\]]*\])+$", "", parts[0])
    if len(parts) > 1 and (head in labels or re.fullmatch(r"genblk\d+", head)):     # unnamed blocks: yosys genblkN
        return _resolve(scopes, mod, parts[1:], master)
    return why


def _placed_instances(txt):
    """[(instance path, master or None)] named in a static macro placement Tcl: foreach lists with an `inst` variable
    and literal place_macro -macro_name lines."""
    out = []
    for vars_, body in _foreach_lists(txt):
        if "inst" not in vars_:
            continue
        vals, n = _tcl_list(body), len(vars_)
        for k in range(0, len(vals) - n + 1, n):
            row = dict(zip(vars_, vals[k:k + n]))
            out.append((row["inst"], row.get("master")))
    for m in re.finditer(r"place_macro\s+-macro_name\s+(\{[^}]*\}|[^\s$]\S*)", txt):
        out.append((m.group(1).strip("{}"), None))
    return [(name.replace("\\[", "[").replace("\\]", "]"), master) for name, master in out]


def macro_instances(kd):
    kd = Path(kd)
    cfg = _mk(kd)
    mp = _kfile(kd, cfg.get("MACRO_PLACEMENT_TCL", "") or "/")
    if not cfg.get("MACRO_PLACEMENT_TCL") or mp is None or not mp.is_file():
        return [], dict(applies=False)
    named = _placed_instances(mp.read_text(errors="replace"))
    if not named:
        return [], dict(applies=False, reason="placement names masters/patterns, no instance paths")
    scopes, top = _rtl_scopes_cached(kd)
    if len(top) != 1 or top[0] not in scopes:
        return [f"DESIGN_NAME {top} not defined by a staged source: {len(named)} placed instance(s) unresolvable"], \
            dict(applies=True, placed=len(named))
    err = []
    for path, master in named:
        problem = _resolve(scopes, top[0], path.split("."), master)
        if problem:
            err.append(f"PLAN-SRC-MACRO placed macro {path}: {problem} (path from {top[0]}; the plan names a macro "
                       f"path the kit RTL source does not have: point the kit at a source/bind matching the plan)")
    return err, dict(applies=True, placed=len(named), resolved=len(named) - len(err))


_EDGE_OBS = re.compile(r"ot_edge_obs|edge_obs")


def is_edge_obstruction(kd, value, _depth=0):
    """a DETAIL_ROUTE hook value (config.mk, /work/...) that is, or sources, a temporary macro-edge route blockage."""
    if _EDGE_OBS.search(value):
        return True
    p = Path(kd) / value.replace("/work/", "", 1)
    if value.startswith("/") and not value.startswith("/work/") or not p.is_file():
        return False
    text = p.read_text(errors="replace")
    if _EDGE_OBS.search(text):
        return True
    return _depth < 2 and any(is_edge_obstruction(kd, s, _depth + 1)
                              for s in re.findall(r"^\s*source\s+(\S+)", text, re.M))


def edge_obstruction_hooks(kd):
    """COL-ABUT 12-05 (advisory): temporary route blockages along macro edges created in a detail-route hook.  Measured on
    the S81 BF wing (BFWING-ROUTE, 12.96-um channel): arms a1-a5 with the hooks stayed at >= 170 DRT violations, arms
    without them reached 1.  Drop the lines (abut_g0.py strip-hooks KIT)."""
    cfg = _mk(kd)
    err = [f"{v} = {cfg[v]}: edge-obstruction route hook (detail route did not converge with it; abut_g0.py strip-hooks)"
           for v in ("PRE_DETAIL_ROUTE_TCL", "POST_DETAIL_ROUTE_TCL") if cfg.get(v) and is_edge_obstruction(kd, cfg[v])]
    return err, dict(applies=True)


CHECKS = ("corner_modes", "ff_binding", "clock_pin_geometry", "rc_calibration", "duplicate_modules", "keep_hook",
          "pins_canonical", "mesh_vias", "macro_channels", "clock_entry_clear", "island_macro_clear", "macro_pin_grid",
          "reserved_macro_pin_access", "macro_instances", "edge_obstruction_hooks", "plan_fidelity", "plan_frame",
          "m1v1_route_hook")
# OWNER 11-03 07:0x (KW-FIX-4): the only contract checks that block a kit (kit_preflight) are certain tool failures:
# duplicate_modules = Yosys "Re-definition of module"; macro_instances = place_macro / MACRO_PLACEMENT_TCL on an instance
# the netlist does not have (OpenROAD error).  Every other check is a design target, reported as contract_advisory.
# m1v1_route_hook (COORD 26 Dec) reports no error before M1V1_REFUSE_AT, so it only blocks from then on.
TOOL_FAIL_CHECKS = ("duplicate_modules", "macro_instances", "m1v1_route_hook")
M1V1_REFUSE_AT = 1798389900    # 2026-12-27 08:45 -0800
MACRO_GEOMETRY_CHECKS = ("macro_channels", "clock_entry_clear", "macro_pin_grid", "reserved_macro_pin_access")


def is_core_kit(kd):
    """hard-core kit (S81/HEAD/QC/KV/HBM core generators): core freeze schema, core master slice, or core.json."""
    kd = Path(kd)
    try:
        if "core" in str(json.loads((kd / "freeze.json").read_text()).get("schema", "")):
            return True
    except (OSError, ValueError):
        pass
    try:
        if json.loads((kd / "master_slice.json").read_text()).get("kind") == "core":
            return True
    except (OSError, ValueError):
        pass
    return (kd / "core.json").is_file() or (kd / "core_infra_plan.json").is_file()


def m1v1_route_hook(kd, now=None):
    """A kit that still has to detail route must source m1v1_route_rules.tcl before detail route (PRE_DETAIL_ROUTE_TCL).

    The global-route hook alone does not count: a later step can put back a 5_1_grt.odb saved without the rules while the log
    of the run that loaded them stays (gunit t295 12-27: hold_after_tt RESTORE, detail route ran at 18 nm)."""
    kd = Path(kd)
    mk = kd / "config.mk"
    if not mk.is_file() or list(kd.glob("run/results/asap7/*/*/5_2_route.odb")):
        return [], dict(applies=False)
    cfg = mk.read_text()
    loaded = False
    for var in ["PRE_DETAIL_ROUTE_TCL"]:
        found = re.findall(r"^(?:override\s+)?export\s+%s\s*[:?]?=\s*/work/(\S+)\s*$" % var, cfg, re.M)
        if not found:
            continue
        name = found[-1]
        hook = kd / name
        if name == "m1v1_route_rules.tcl" or (hook.is_file() and re.search(
                r"^\s*source\s+/work/m1v1_route_rules\.tcl\b", hook.read_text(), re.M)):
            loaded = True
    rules = kd / "m1v1_route_rules.tcl"
    if loaded and rules.is_file() and "M1V1-RULES" in rules.read_text():
        record = kd / "m1v1_fallback.json"
        if not record.is_file():
            chosen = kd / "m1v1_select.json"
            if not chosen.is_file():
                return [], dict(applies=True)
            sel = json.loads(chosen.read_text())
            if not rules.read_text().startswith("set ::m1v1_nm {M1 %d V1 %d}" % (sel["m1_nm"], sel["v1_nm"])):
                return [], dict(applies=True)    # the kit's rules are not the recorded set any more
            warning = f"M1/V1 rule set {sel['rules']} selected (m1v1_select.json): no signature without a clean M1/V1 check"
            print(f"WARNING m1v1_route_hook {warning}", file=sys.stderr)
            return [], dict(applies=True, warning=warning, selected=sel)
        warning = "DRT-1231 fallback in force (m1v1_fallback.json): label the row; no signature without a clean M1/V1 check"
        print(f"WARNING m1v1_route_hook {warning}", file=sys.stderr)
        return [], dict(applies=True, warning=warning, fallback=json.loads(record.read_text()))
    msg = ("detail route would run without m1v1_route_rules.tcl (M1.S.2 / M1.S.6 / V1.S.4 markers): copy it into the kit and "
           "run tools/die_plan/m1v1_wire.py on the kit (only the PRE_DETAIL_ROUTE_TCL form counts, not the global-route hook alone); "
           "a database that stops with DRT-1231: m1v1_wire.py KIT --fallback LOG --m1 NM --v1 NM")
    if (time.time() if now is None else now) < M1V1_REFUSE_AT:
        print(f"WARNING m1v1_route_hook {msg} (refused from 2026-12-27 08:45)", file=sys.stderr)
        return [], dict(applies=True, warning=msg)
    return [msg], dict(applies=True)


def run_all(kd, plan_dir=None, *, plan=None):
    out = {}
    macro_plan = _MacroPlan(kd, plan or plan_dir, directory=not plan)
    report_plan = _report_plan(kd, macro_plan)     # one parse shared by the report-only plan rows
    for name in CHECKS:
        fn = globals()[name]
        try:
            if name in MACRO_GEOMETRY_CHECKS or name == "island_macro_clear":
                errors, info = fn(kd, macro_plan)
            elif name in PLAN_REPORT_CHECKS:
                errors, info = fn(kd, report_plan)
            elif name == "pins_canonical":
                errors, info = fn(kd, plan_dir)
            else:
                errors, info = fn(kd)
        except Exception as error:
            errors, info = [f"check could not run: {type(error).__name__}: {error}"], dict(applies=True)
        for w in info.get("pin_width_warnings", ()):
            print(f"WARNING {name} {w}", file=sys.stderr)
        if name in MACRO_GEOMETRY_CHECKS and errors == [MACRO_PLAN_UNAVAILABLE]:
            verdict, errors = "SKIP", []
            info["reason"] = MACRO_PLAN_UNAVAILABLE
        else:
            verdict = "FAIL" if errors else ("PASS" if info.get("applies", True) else "NA")
        out[name] = dict(verdict=verdict, errors=errors[:40], n_errors=len(errors), info=info)
    return out
