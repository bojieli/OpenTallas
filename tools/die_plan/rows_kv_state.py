#!/usr/bin/env python3
"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): rows_kv_state.py PLAN_IN PLAN_OUT REPORT --asbuilt AB --from PLAN.json:SIDECAR.json:TYPE_REGEX [--from ...]   (KV-AREA-C1)
STATE row: put the type records of a kit plan (the plan a family's kits / routed records were built from) in place, with what is keyed
by the type: die.clock tap_offset / tap_window per_port_ps rows, reset.in_sites, the landing sidecar's collector.types entry; lane cycles
re-derived (rigid_refloor.relatency).  Refused when a replaced type's outline differs from the input plan's (the die does not move here).
cwd = launch tree; the sidecar named by --asbuilt is rewritten in place (private fork only)."""
import copy, json, lzma, os, re, sys
from pathlib import Path


def load(p):
    """json file, plain or .xz (the kit plans live compressed in the die plan tree, shas in SHA256SUMS)"""
    p = Path(p)
    return json.loads(lzma.open(p, 'rt').read() if p.suffix == '.xz' else p.read_text())


def main(argv):
    pin, pout, report = argv[:3]
    a = argv[3:]
    asbuilt = a[a.index("--asbuilt") + 1]
    specs = [a[i + 1] for i, v in enumerate(a) if v == "--from"]
    sys.path.insert(0, os.environ.get("OT_KVS_TOOLS") or str(Path.cwd() / "tools" / "die_plan"))
    import rigid_refloor as RR
    import schema as SC
    plan = json.loads(Path(pin).read_text())
    base = copy.deepcopy(plan)
    sc = Path(json.loads(Path(asbuilt).read_text())["clock_landing_table"])
    sc = sc if sc.is_absolute() else Path.cwd() / sc
    side = json.loads(sc.read_text())
    done, missing = {}, []
    for spec in specs:
        f, sf, rx = spec.split(":", 2)
        src, sside = load(f), load(sf)
        for tn in sorted(plan["partition_types"]):
            if not re.search(rx, tn):
                continue
            new = src["partition_types"].get(tn)
            if new is None:
                missing.append(tn + ": not in " + f)
                continue
            if new.get("outline_um") != plan["partition_types"][tn].get("outline_um"):
                raise SystemExit("KV_STATE: %s outline %s in %s differs from the plan's %s" % (tn, new.get("outline_um"), f, plan["partition_types"][tn].get("outline_um")))
            changed = new != plan["partition_types"][tn]
            plan["partition_types"][tn] = new
            for k in ("tap_offset", "tap_window"):
                have = ((plan["clock"].get(k) or {}).get("per_port_ps") or {})
                got = ((src["clock"].get(k) or {}).get("per_port_ps") or {}).get(tn)
                if got is not None:
                    plan["clock"].setdefault(k, {}).setdefault("per_port_ps", {})[tn] = got
                else:
                    have.pop(tn, None)
            ins = (src.get("reset") or {}).get("in_sites") or {}
            if tn in ins:
                plan["reset"].setdefault("in_sites", {})[tn] = ins[tn]
            st = ((sside.get("collector") or {}).get("types") or {}).get(tn)
            if st is not None:
                side["collector"]["types"][tn] = st
            done[tn] = dict(source=Path(f).name, record_changed=changed)
    cycles = RR.relatency(plan, SC.Plan(copy.deepcopy(base)))
    real = sc.resolve()
    if not real.is_relative_to(Path.cwd().resolve().parent):
        raise SystemExit("KV_STATE: %s lies outside the gate out dir; run on a private fork" % real)
    tmp = real.with_name(real.name + ".%d.tmp" % os.getpid())
    tmp.write_text(json.dumps(side, separators=(",", ":")) + "\n")
    os.replace(tmp, real)
    Path(pout).write_text(json.dumps(plan, separators=(",", ":")) + "\n")
    changed = sorted(t for t, v in done.items() if v["record_changed"])
    Path(report).write_text(json.dumps(dict(types=done, missing=missing, lane_cycles=cycles, tap_types=changed, violations=missing,
                                            intended_drops=["DROP partition_types.%s.*  # KV-STATE: record taken from the kit plan" % t for t in changed]),
                                       indent=1, default=str) + "\n")
    print("KV_STATE replaced", len(done), "changed", len(changed), "missing", missing[:4], "lane cycles", str(cycles)[:200], flush=True)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
