#!/usr/bin/env python3
"""rows_kv_pcdrop.py PLAN_IN PLAN_OUT REPORT [--plan-dir DIR] [--types REGEX] [--access-um U]   (KV-AREA-HUB 12-09; script row for row_gate)

PLACE-KV-PC / DIE-S81-KV 12-08 18:29 (DROP-OK): the die clock-tree reservations of a pc type that lie on a macro footprint or within pin-access
distance in front of a macro pin face are REMOVED, not moved: clock.reserved_sites_um rows of kind die_clock_tree (each row also carries its
stack and its PG-cut window: one record), clock.die_islands_um rects and clock.die_bays_um rects.  channel_keepout rows are not die clock
reservations: never dropped, reported when they conflict.  Measured (PLACE-KV-PC): sites ON the 410-pin SRAM west faces gave 161-273 markers
per route, dropping those 3 (arm C) gave 0 on the SRAMs, sites 5-40 um in front gave none.  Pin-access distance = rows_kv_hubrepack.PIN_ACCESS_UM
(4.0 um since COORD 12-09, was 2.0 um = PLACE-KV-PC's first number; 0-5 um in front is not measured; --access-um overrides).

Nothing else changes: outline, hard cores, pins, RTL, stations, taps are untouched; the row refuses to write a plan in which any other key of
any type differs.  FAILING self-check: no die reservation of any selected type on a footprint or within the access distance of a pin face
(the same function as the hub and hgi rows: rows_kv_hubrepack.reservation_conflicts).
Types: default ^kv3_pc (all pc types)."""
import copy
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_hubrepack as R  # noqa: E402

DIE_KINDS = ("die_clock_tree",)
TYPES = r"^kv3_pc"


def drop_type(t, macros, access):
    """remove the conflicting die clock reservations of type t in place -> record"""
    found = R.reservation_conflicts(t, macros, access, kinds=DIE_KINDS)
    rec = dict(dropped=[], channel_keepout_conflicts=[], kept={})
    gone = {}
    for c in found:
        gone.setdefault(c["where"], set()).add(c["index"])
        rec["dropped"].append(c)
    ck = t.get("clock") or {}
    for where, idx in gone.items():
        rows = ck[where]
        keep = [r for i, r in enumerate(rows) if i not in idx]
        if keep:
            ck[where] = keep
        else:
            del ck[where]
    rec["channel_keepout_conflicts"] = [c for c in R.reservation_conflicts(t, macros, access, kinds=("channel_keepout",))
                                        if c["where"] == "reserved_sites_um" and c["kind"] == "channel_keepout"]
    rec["kept"] = {k: len(ck.get(k) or []) for k in ("reserved_sites_um", "die_islands_um", "die_bays_um")}
    return rec


def only_reservations_differ(before, after):
    """True when the two type records differ only in clock.reserved_sites_um / die_islands_um / die_bays_um"""
    x, y = copy.deepcopy(before), copy.deepcopy(after)
    for v in (x, y):
        for k in ("reserved_sites_um", "die_islands_um", "die_bays_um"):
            (v.get("clock") or {}).pop(k, None)
    return x == y


def main(argv):
    rest = list(argv)
    rx_s, access = TYPES, R.PIN_ACCESS_UM
    for flag in ("--types", "--access-um"):
        while flag in rest:
            i = rest.index(flag)
            if i + 1 >= len(rest):
                raise SystemExit("KV_PCDROP: %s needs a value" % flag)
            val = rest[i + 1]
            del rest[i:i + 2]
            if flag == "--types":
                rx_s = val
            else:
                access = float(val)
    pin, pout, report = R.parse_args(rest)
    root = Path.cwd()
    R.EXTRA_ROOTS[:] = [str(R.plan_dir_of(pin, root))]
    plan = json.loads(Path(pin).read_text())
    types = sorted(t for t in plan["partition_types"] if re.search(rx_s, t) and plan["partition_types"][t].get("hard_cores"))
    if not types:
        raise SystemExit("KV_PCDROP: no type matches %s" % rx_s)
    R.check_refs(plan, types, root)
    before = copy.deepcopy({t: plan["partition_types"][t] for t in types})
    rec, left = {}, {}
    for tn in types:
        t = plan["partition_types"][tn]
        macros = R.macros_of(t, root)
        rec[tn] = drop_type(t, macros, access)
        if not only_reservations_differ(before[tn], t):
            raise SystemExit("KV_PCDROP: %s changed something besides the reservations" % tn)
        again = [c for c in R.reservation_conflicts(t, macros, access, kinds=DIE_KINDS)]
        if again:
            left[tn] = again
        n = collections_count(rec[tn]["dropped"])
        print("KV_PCDROP", tn, "dropped", n, "kept", rec[tn]["kept"], "channel_keepout on a macro", len(rec[tn]["channel_keepout_conflicts"]), flush=True)
    Path(pout).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    Path(report).write_text(json.dumps(dict(row="KV-PCDROP", access_um=access, types=rec, self_check=left), indent=1) + "\n")
    tot = sum(len(r["dropped"]) for r in rec.values())
    print("KV_PCDROP self-check (die reservation on a footprint or within %.1f um of a pin face): %d finding(s); %d reservation(s) dropped in %d type(s)" % (
        access, sum(map(len, left.values())), tot, sum(1 for r in rec.values() if r["dropped"])), flush=True)
    if left:
        raise SystemExit("KV_PCDROP self-check failed: %s" % {t: "%d, first %s" % (len(v), v[0]) for t, v in left.items()})
    return 0


def collections_count(rows):
    out = {}
    for c in rows:
        out[c["where"]] = out.get(c["where"], 0) + 1
    return out


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
