#!/usr/bin/env python3
"""KV-PV-STRAP 12-16: PG-EDGE-HALO-1 type overlay (type-overlay-1, KIT-OVERLAY-1) for the kv_cland *_ns ring cores.

kv_cland_w<W>_ns_* landing-ring macros have M5 signal pins on every track of their N and S faces.  With pdngen -halo 0 the
tile VSS/VDD M5 straps start about 96 nm above the face, over those pins, and detailed route leaves VSS/signal shorts.
hard_cores[].pg_halo_um = 1.296 makes gen_phys.core_pg_grids emit a core_pg_M5_h1296 macro grid with -halo 1.296 (gen_phys
core_pg_halos).  Pilot, kv3_pv_v5 with the halo: strap shorts 13 -> 0, router DRC 57 -> 3, macro_overlaps 24 -> 0, PG PASS.
The die-wide M6 rows do not move with the halo (known, not needed).  The *_ew masters are not touched.

    python3 -I tools/die_plan/kv_cland_pghalo_overlay.py make PLAN --type T [--halo 1.296] --out OVERLAY.json
    python3 -I tools/die_plan/kv_cland_pghalo_overlay.py list PLAN [--types-re RE]
    python3 -I tools/die_plan/type_overlay.py check PLAN OVERLAY.json          # then gen.py phys --type-overlay OVERLAY.json

make writes {"format": "type-overlay-1", "type": T, "base_plan_sha256": <type_overlay.plan_sha(PLAN)>,
"hard_cores": {inst: {"pg_halo_um": h}}} for every hard core of T whose module matches NS_MODULE.  A core that already
carries h is skipped (all of them: NOOP, nothing written, exit 0).  Refused (exit 2, nothing written):
  - no hard core of T matches NS_MODULE;
  - T has core_pg_connect explicitly false (core_pg_grids emits no grid, the halo is inert: ADV-PG-HALO-APPLIED HALO-INERT);
  - h outside (MIN_HALO_UM, type_overlay.PG_HALO_MAX_UM] = (0.3, 10] um (ADV-PG-HALO-APPLIED HALO-SMALL floor, the overlay's cap);
  - a matching core already carries a different nonzero pg_halo_um (the overlay would silently replace a chosen halo).
The overlay is applied once to PLAN (type_overlay.apply_overlay, the allowlist step) before it is written; the full
type-scoped validation is `type_overlay.py check`.
"""
import argparse
import json
import math
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import type_overlay as TO  # noqa: E402

NS_MODULE = re.compile(r"^kv_cland_w[0-9]+_ns_")
DEFAULT_HALO_UM = 1.296
MIN_HALO_UM = 0.3                 # adv_pg_halo_applied.MIN_HALO_UM default (that one is env-overridable; this one is not)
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


def ns_cores(t):
    """the hard-core rows of partition type `t` whose module matches NS_MODULE, in plan order"""
    return [hc for hc in (t.get("hard_cores") or []) if isinstance(hc, dict) and NS_MODULE.match(str(hc.get("module") or ""))]


def make_overlay(raw, tn, halo=DEFAULT_HALO_UM):
    """(overlay or None when every matching core already carries `halo`, [inst already at halo]); Refused on any guard."""
    if isinstance(halo, bool) or not isinstance(halo, (int, float)) or not math.isfinite(halo) \
            or not MIN_HALO_UM < halo <= TO.PG_HALO_MAX_UM:
        raise Refused(f"halo {halo!r} outside ({MIN_HALO_UM:g}, {TO.PG_HALO_MAX_UM:g}] um")
    t = (raw.get("partition_types") or {}).get(tn)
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
    return ov, done


def list_rows(raw, types_re=None):
    """[(type, core_pg_connect, [(inst, module, current halo)])] for every type with at least one matching core"""
    rx = re.compile(types_re) if types_re else None
    out = []
    for tn, t in sorted((raw.get("partition_types") or {}).items()):
        if not isinstance(t, dict) or (rx and not rx.search(tn)):
            continue
        cores = ns_cores(t)
        if cores:
            out.append((tn, t.get("core_pg_connect"), [(hc.get("inst"), hc.get("module"), hc.get("pg_halo_um")) for hc in cores]))
    return out


def _write(path, ov):
    p = Path(path)
    tmp = p.with_name(f".{p.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(ov, indent=1, sort_keys=True) + "\n")
    tmp.replace(p)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make")
    m.add_argument("plan")
    m.add_argument("--type", required=True)
    m.add_argument("--halo", type=float, default=DEFAULT_HALO_UM)
    m.add_argument("--out", required=True)
    ls = sub.add_parser("list")
    ls.add_argument("plan")
    ls.add_argument("--types-re")
    a = ap.parse_args(argv)
    raw = TO.load_json(a.plan)
    if a.cmd == "list":
        rows = list_rows(raw, a.types_re)
        for tn, conn, cores in rows:
            tag = " INERT(core_pg_connect false)" if conn is False else ""
            print(f"{tn}{tag}: {len(cores)} core(s)")
            for inst, mod, h in cores:
                print(f"  {inst} {mod} pg_halo_um={h if h is not None else 0}")
        print(f"KV_CLAND_PGHALO LIST {len(rows)} type(s), {sum(len(c) for _t, _c, c in rows)} core(s)")
        return 0
    try:
        ov, done = make_overlay(raw, a.type, a.halo)
    except (Refused, TO.OverlayError) as e:
        print(f"KV_CLAND_PGHALO REFUSED {e}")
        return 2
    if ov is None:
        print(f"KV_CLAND_PGHALO NOOP type {a.type}: all {len(done)} matching core(s) already carry pg_halo_um {a.halo:g}; "
              f"{a.out} not written")
        return 0
    _write(a.out, ov)
    print(f"KV_CLAND_PGHALO OK type {a.type}: pg_halo_um {a.halo:g} on {len(ov['hard_cores'])} core(s)"
          + (f", {len(done)} already set" if done else "") + f" -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
