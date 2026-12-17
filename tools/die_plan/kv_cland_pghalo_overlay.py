#!/usr/bin/env python3
"""KV-PV-STRAP 12-16: PG-EDGE-HALO-1 type overlay (type-overlay-1, KIT-OVERLAY-1) for the kv_cland *_ns ring cores.

kv_cland_w<W>_ns_* landing-ring macros have M5 signal pins on every track of their N and S faces.  With pdngen -halo 0 the
tile VSS/VDD M5 straps start about 96 nm above the face, over those pins, and detailed route leaves VSS/signal shorts.
hard_cores[].pg_halo_um = 1.296 makes gen_phys.core_pg_grids emit a core_pg_M5_h1296 macro grid with -halo 1.296 (gen_phys
core_pg_halos).  Pilot, kv3_pv_v5 with the halo: strap shorts 13 -> 0, router DRC 57 -> 3, macro_overlaps 24 -> 0, PG PASS.
The die-wide M6 rows do not move with the halo (known, not needed).  The *_ew masters are not touched.

    python3 -I tools/die_plan/kv_cland_pghalo_overlay.py make PLAN --type T [--halo 1.296] --out OVERLAY.json [--root VIEWROOT]
    python3 -I tools/die_plan/kv_cland_pghalo_overlay.py list PLAN [--types-re RE] [--halo 1.296] [--root VIEWROOT]
    python3 -I tools/die_plan/type_overlay.py check PLAN OVERLAY.json          # then gen.py phys --type-overlay OVERLAY.json

make writes {"format": "type-overlay-1", "type": T, "base_plan_sha256": <type_overlay.plan_sha(PLAN)>,
"hard_cores": {inst: {"pg_halo_um": h}}} for every hard core of T whose module matches NS_MODULE.  A core that already
carries h is skipped.  Exit codes:
  0  OK: OVERLAY.json written.
  0  NOOP: every matching core already carries h; nothing is written and a stale OVERLAY.json is REMOVED, so a later
     `gen.py phys --type-overlay OVERLAY.json` fails on the missing file instead of reading an overlay of another plan.
  2  REFUSED with no cleanup if --out aliases PLAN or the paths cannot be compared.
  2  REFUSED (no traceback; nothing written, a stale OVERLAY.json removed, no temp file left):
     - the plan cannot be read, the output cannot be written, or --types-re is not a regex;
     - no hard core of T matches NS_MODULE;
     - T has core_pg_connect explicitly false (core_pg_grids emits no grid, the halo is inert: ADV-PG-HALO-APPLIED HALO-INERT);
     - h outside (MIN_HALO_UM, MAX_HALO_UM] = (0.3, 8.64] um, the ADV-PG-HALO-APPLIED HALO-SMALL / HALO-LARGE defaults
       (above 8.64 the tile PG is cut back far enough to starve the macro supply; type_overlay itself allows up to 10);
     - a matching core already carries a different nonzero pg_halo_um, or one that is not a number >= 0;
     - HALO GRID: an edited core does not land in a `core_pg_<layer>_h<h>` macro grid of gen_phys.core_pg_grids on the
       overlaid plan, i.e. pdngen would never see the halo: its view takes the M7 publish path (core_pg_mode 'publish'),
       has no landable PG geometry (implicit core_pg_connect skips it), or cannot be read at all.  The views are resolved
       as the kit does (gen_phys.type_macros; --root, else gen_phys.view_root / OT_REPO_ROOT), so the check needs them.
The overlay is applied once to PLAN (type_overlay.apply_overlay, the allowlist step) before it is written; the full
type-scoped validation is `type_overlay.py check`.

An overlay covers ONE type.  Other types that place the same *_ns modules without a halo are printed as
`KV_CLAND_PGHALO UNCOVERED <type>: ...` with the make command for each (ADV-PG-HALO-APPLIED would call them HALO-DROPPED);
they are not refused, each needs its own overlay (a type-overlay-1 file is per type and per base plan).
`list` prints, per type, the matching cores, their current halo and whether each would land in a halo grid at --halo.
"""
import argparse
import copy
import json
import math
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import type_overlay as TO  # noqa: E402

NS_MODULE = re.compile(r"^kv_cland_w[0-9]+_ns_")
DEFAULT_HALO_UM = 1.296
MIN_HALO_UM = 0.3                 # adv_pg_halo_applied.MIN_HALO_UM default (that one is env-overridable; these are not)
MAX_HALO_UM = 8.64                # adv_pg_halo_applied.MAX_HALO_UM default (2 M5 pairs x 1 M7 stripe pitch)
EPS = 1e-9


class Refused(Exception):
    pass


def _halo(hc):
    """the core's current pg_halo_um as a float (absent/None = 0); Refused on a value that is not a finite number >= 0"""
    v = hc.get("pg_halo_um")
    if v is None:
        return 0.0
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0:
        raise Refused(f"hard core {hc.get('inst')!r}: existing pg_halo_um {v!r} is not a finite number >= 0")
    return float(v)


def _check_halo(halo):
    if isinstance(halo, bool) or not isinstance(halo, (int, float)) or not math.isfinite(halo) \
            or not MIN_HALO_UM < halo <= MAX_HALO_UM:
        raise Refused(f"halo {halo!r} outside ({MIN_HALO_UM:g}, {MAX_HALO_UM:g}] um")


def _types(raw):
    pt = raw.get("partition_types") if isinstance(raw, dict) else None
    if not isinstance(pt, dict):
        raise Refused("the plan has no partition_types object")
    return pt


def ns_cores(t):
    """the hard-core rows of partition type `t` whose module matches NS_MODULE, in plan order"""
    return [hc for hc in (t.get("hard_cores") or []) if isinstance(hc, dict) and NS_MODULE.match(str(hc.get("module") or ""))]


def _pinst(hc):
    """the placed (kit) instance name of a hard core: what type_macros and core_pg_halos key on"""
    return hc.get("physical_inst") or hc["inst"]


def halo_grid_status(raw, tn, insts, halo, root=None):
    """{inst: None when it lands in a core_pg_*_h<halo> grid of gen_phys.core_pg_grids with -halo halo, else the reason}
    for hard cores `insts` of type tn, evaluated with pg_halo_um = halo on those cores (other types untouched)."""
    import gen_phys as GP
    import schema as S
    pt = dict(_types(raw))
    t = pt[tn] = copy.deepcopy(pt[tn])
    want = set(insts)
    rows = [hc for hc in t.get("hard_cores") or [] if hc.get("inst") in want]
    for hc in rows:
        hc["pg_halo_um"] = halo
    out = {}
    try:
        P = S.Plan(dict(raw, partition_types=pt))
        if not GP.core_pg_on(P, tn):
            return {i: "core_pg_connect is false: no macro grid" for i in insts}
        macros = {m[0]: m for m in GP.type_macros(P, tn, root)}
    except Exception as exc:                     # a view or plan the kit could not read either: fail closed
        return {i: f"kit macros of {tn} unreadable ({type(exc).__name__}: {exc})" for i in insts}
    grid = f"_h{round(halo * 1000)}}}"
    hs = "-halo {" + GP._fmt_um(halo) + "}"
    for hc in rows:
        inst, pi = hc["inst"], _pinst(hc)
        if pi not in macros:
            out[inst] = f"{pi} is not a placed macro of {tn} (no lef?)"
            continue
        try:
            lines = GP.core_pg_grids(P, tn, [macros[pi]], root)
        except Exception as exc:
            out[inst] = f"core_pg_grids raised {type(exc).__name__}: {exc}"
            continue
        if any(ln.startswith("define_pdn_grid -macro") and grid in ln and hs in ln for ln in lines):
            out[inst] = None
        else:
            why = [ln for ln in lines if ln.startswith("#")]
            out[inst] = "no halo grid" + (f": {why[0][:200]}" if why else "")
    return out


def make_overlay(raw, tn, halo=DEFAULT_HALO_UM, root=None, grid_check=True):
    """(overlay or None when every matching core already carries `halo`, [inst already at halo]); Refused on any guard."""
    _check_halo(halo)
    t = _types(raw).get(tn)
    if not isinstance(t, dict):
        raise Refused(f"type {tn!r} is not a partition type of the plan")
    if t.get("core_pg_connect") is False:
        raise Refused(f"type {tn}: core_pg_connect is false, gen_phys.core_pg_grids emits no macro grid and the halo would be "
                      "inert (ADV-PG-HALO-APPLIED HALO-INERT)")
    cores = ns_cores(t)
    if not cores:
        raise Refused(f"type {tn}: no hard core with a module matching {NS_MODULE.pattern}")
    edits, done = {}, []
    for hc in cores:
        inst, cur = hc.get("inst"), _halo(hc)
        if cur > 0 and abs(cur - halo) > EPS:
            raise Refused(f"type {tn}: hard core {inst!r} ({hc.get('module')}) already has pg_halo_um {cur:g} != {halo:g}")
        if cur > 0:
            done.append(inst)
            continue
        edits[inst] = {"pg_halo_um": halo}
    if not edits:
        return None, done
    ov = {"format": TO.FORMAT, "type": tn, "base_plan_sha256": TO.plan_sha(raw), "hard_cores": edits}
    TO.apply_overlay(raw, ov)                      # allowlist step of type_overlay (unknown inst, key, range): raises OverlayError
    if grid_check:
        bad = {i: why for i, why in halo_grid_status(raw, tn, sorted(edits), halo, root).items() if why}
        if bad:
            raise Refused(f"type {tn}: HALO GRID: {len(bad)} core(s) would not land in a -halo {halo:g} macro grid "
                          "(pdngen never sees the halo): " + "; ".join(f"{i}: {w}" for i, w in sorted(bad.items())))
    return ov, done


def uncovered_types(raw, tn):
    """{other type: [(inst, module)]} of hard cores, outside type tn, that place one of tn's *_ns modules with no halo"""
    mods = {hc.get("module") for hc in ns_cores(_types(raw)[tn])}
    out = {}
    for on, t in sorted(_types(raw).items()):
        if on == tn or not isinstance(t, dict):
            continue
        for hc in ns_cores(t):
            try:
                h = _halo(hc)
            except Refused:
                h = 0.0
            if hc.get("module") in mods and h == 0:
                out.setdefault(on, []).append((hc.get("inst"), hc.get("module")))
    return out


def list_rows(raw, types_re=None):
    """[(type, core_pg_connect, [(inst, module, current halo)])] for every type with at least one matching core"""
    rx = re.compile(types_re) if types_re else None
    out = []
    for tn, t in sorted(_types(raw).items()):
        if not isinstance(t, dict) or (rx and not rx.search(tn)):
            continue
        cores = ns_cores(t)
        if cores:
            out.append((tn, t.get("core_pg_connect"), [(hc.get("inst"), hc.get("module"), hc.get("pg_halo_um")) for hc in cores]))
    return out


def _unlink(path):
    try:
        Path(path).unlink()
        return True
    except FileNotFoundError:
        return False
    except OSError:
        return False


def _write(path, ov):
    p = Path(path)
    tmp = None
    try:
        with tempfile.NamedTemporaryFile("w", dir=p.parent, prefix=".overlay-", suffix=".tmp", delete=False) as f:
            tmp = Path(f.name)
            json.dump(ov, f, indent=1, sort_keys=True)
            f.write("\n")
        tmp.replace(p)
    finally:
        if tmp is not None:
            _unlink(tmp)


def _load(path):
    try:
        return TO.load_json(path)
    except (OSError, ValueError, EOFError) as exc:        # missing / unreadable / not JSON / bad gzip
        raise Refused(f"cannot read plan {path}: {type(exc).__name__}: {exc}")


def _list(a):
    raw = _load(a.plan)
    _check_halo(a.halo)
    try:
        rows = list_rows(raw, a.types_re)
    except re.error as exc:
        raise Refused(f"--types-re {a.types_re!r} is not a regex: {exc}")
    for tn, conn, cores in rows:
        tag = " INERT(core_pg_connect false)" if conn is False else ""
        st = {} if conn is False else halo_grid_status(raw, tn, [c[0] for c in cores], a.halo, a.root)
        print(f"{tn}{tag}: {len(cores)} core(s)")
        for inst, mod, h in cores:
            g = "" if conn is False else ("  halo-grid ok" if st.get(inst) is None else f"  NO-HALO-GRID ({st[inst]})")
            print(f"  {inst} {mod} pg_halo_um={h if h is not None else 0}{g}")
    print(f"KV_CLAND_PGHALO LIST {len(rows)} type(s), {sum(len(c) for _t, _c, c in rows)} core(s)")
    return 0


def _make(a):
    # Check before even the refusal cleanup. A stale output can alias PLAN.
    plan, out = Path(a.plan), Path(a.out)
    try:
        if plan.resolve() == out.resolve() or plan.samefile(out):
            raise Refused("--out aliases input plan")
    except FileNotFoundError:
        pass
    except (OSError, RuntimeError) as exc:
        raise Refused(f"cannot compare input and output paths: {exc}") from exc
    try:
        raw = _load(a.plan)
        ov, done = make_overlay(raw, a.type, a.halo, a.root)
    except Refused:
        _unlink(a.out)
        raise
    unc = uncovered_types(raw, a.type)
    for on, cores in unc.items():
        print(f"KV_CLAND_PGHALO UNCOVERED {on}: {len(cores)} core(s) of the same *_ns module(s) without a halo "
              f"({', '.join(sorted({m for _i, m in cores}))}); make {a.plan} --type {on} --out <OVERLAY>")
    if ov is None:
        gone = _unlink(a.out)
        print(f"KV_CLAND_PGHALO NOOP type {a.type}: all {len(done)} matching core(s) already carry pg_halo_um {a.halo:g}; "
              f"{a.out} not written" + (" (stale file removed)" if gone else ""))
        return 0
    try:
        _write(a.out, ov)
    except OSError as exc:
        _unlink(a.out)
        raise Refused(f"cannot write {a.out}: {type(exc).__name__}: {exc}")
    print(f"KV_CLAND_PGHALO OK type {a.type}: pg_halo_um {a.halo:g} on {len(ov['hard_cores'])} core(s)"
          + (f", {len(done)} already set" if done else "") + (f", {len(unc)} other type(s) UNCOVERED" if unc else "")
          + f" -> {a.out}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make")
    m.add_argument("plan")
    m.add_argument("--type", required=True)
    m.add_argument("--out", required=True)
    ls = sub.add_parser("list")
    ls.add_argument("plan")
    ls.add_argument("--types-re")
    for p in (m, ls):
        p.add_argument("--halo", type=float, default=DEFAULT_HALO_UM)
        p.add_argument("--root", help="view root the LEFs resolve against (default: gen_phys.view_root, OT_REPO_ROOT)")
    a = ap.parse_args(argv)
    try:
        return _list(a) if a.cmd == "list" else _make(a)
    except (Refused, TO.OverlayError) as e:
        print(f"KV_CLAND_PGHALO REFUSED {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
