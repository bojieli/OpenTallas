#!/usr/bin/env python3
"""check_qc_suc_arm4.py PLAN TYPE --ref REF_PLAN [--root DIR] [--hop 405] [--no-validate]   (QC-REBUILD-2 12-24, arm 4, DO_NOT_COUNT)

 (a) station rows moved to the grown east face: every internal_stations row with an end at x = outline W has all hops <= --hop (405) between
     [from, regs, to]; its regs are outside every hard core and inside the outline; no row keeps an end at the old east face 1226.88 when W > 1226.88.
 (b) bank seats: every relay_sites key of the rdc / vwa / vwb / vwc banks that differs from REF is outside every hard core, inside the outline (count over --hop reported).
 (c) only the intended keys differ from REF: top-level keys and other types equal; in TYPE only internal_stations[from_um,to_um,regs_um of E rows] and relay_sites
     (bank keys + u_ist_<E row bus>_<k>* keys); clock / taps / hard_cores / outline / ft_slots equal.
 (d) schema.validate(raw) returns no error.
exit 0 = all pass."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_qc_suc_vwc_seat as R  # noqa: E402
from rows_qc_suc_arm4 import l1, OLD_E, OLD_N, BANKS  # noqa: E402


def check(plan, T, ref, root=".", hop=405.0, validate=True):
    bad, info = [], {}
    t, r = plan["partition_types"][T], ref["partition_types"][T]
    W, H = t["outline_um"]
    boxes = R.boxes(t, root)
    erows = []
    for i, s in enumerate(t.get("internal_stations") or []):
        f, to, regs = s.get("from_um"), s.get("to_um"), s.get("regs_um") or []
        if W > OLD_E + 1 and ((f and abs(f[0] - OLD_E) < .01) or (to and abs(to[0] - OLD_E) < .01)):
            bad.append(f"(a) row {i} {s.get('conn')} still has an end at the old east face {OLD_E}")
        if H > OLD_N + 1 and ((f and abs(f[1] - OLD_N) < .01) or (to and abs(to[1] - OLD_N) < .01)):
            bad.append(f"(a) row {i} {s.get('conn')} still has an end at the old north face {OLD_N}")
        if any(e and (abs(e[0] - W) < .01 or abs(e[1] - H) < .01) for e in (f, to)):
            erows.append(i)
            pts = [f] + regs + [to] if f and to else regs
            hops = [l1(a, b) for a, b in zip(pts, pts[1:])]
            info[f"row{i}_max_hop"] = round(max(hops), 1) if hops else 0
            if hops and max(hops) > hop:
                bad.append(f"(a) row {i} {s.get('conn')}: hop {max(hops):.1f} um > {hop:g}")
            for q in regs:
                if any(R.inside(q, b, 0.0) for b in boxes.values()) or not (0 <= q[0] <= W and 0 <= q[1] <= H):
                    bad.append(f"(a) row {i} reg {q} inside a hard core or outside the outline")
    rs, rr = t.get("relay_sites") or {}, r.get("relay_sites") or {}
    chg = [k for k in rs if rs[k] != rr.get(k)]
    new_bank = [k for k in chg if re.match(rf"u_u_suvm_u_vm8q_u_({'|'.join(BANKS)})/q\[", k)]
    other = [k for k in chg if k not in set(new_bank)]
    erbus = [t["internal_stations"][i]["conn"][4:] for i in erows if t["internal_stations"][i]["conn"].endswith("_o")]
    odd = [k for k in other if not any(k.startswith(f"u_ist_{b}_") for b in erbus)]
    info.update(bank_keys_changed=len(new_bank), station_keys_shifted=len(other) - len(odd), odd_keys=len(odd), dropped_keys=len([k for k in rr if k not in rs]))
    if odd:
        bad.append(f"(c) {len(odd)} relay_sites keys changed outside the bank / E-station groups (first {odd[0]})")
    if info["dropped_keys"]:
        bad.append(f"(c) {info['dropped_keys']} relay_sites keys dropped")
    for k in chg:
        q = rs[k]
        if not (0 <= q[0] <= W and 0 <= q[1] <= H):
            bad.append(f"(b) seat {k} {q} outside the outline")
            break
    for k in chg:
        if k in set(new_bank):
            continue
        if any(R.inside(rs[k], b, 0.0) for b in boxes.values()) and not any(R.inside(rr[k], b, 0.0) for b in boxes.values()) if k in rr else False:
            bad.append(f"(b) shifted seat {k} {rs[k]} moved into a hard core")
            break
    over = 0
    for k in new_bank:
        q = rs[k]
        if any(R.inside(q, b, 0.0) for b in boxes.values()) or not (0 <= q[0] <= W and 0 <= q[1] <= H):
            bad.append(f"(b) seat {k} {q} inside a hard core or outside the outline")
            break
    info["bank_seats_checked"] = len(new_bank)
    cref = {}
    for v in rr.values():
        cref[tuple(v)] = cref.get(tuple(v), 0) + 1
    allc = {}
    for v in rs.values():
        allc[tuple(v)] = allc.get(tuple(v), 0) + 1
    newdup = {pos: n for pos, n in allc.items() if n > max(cref.get(pos, 0), 1)}
    info["new_duplicate_seats"] = sum(n - max(cref.get(pos, 0), 1) for pos, n in newdup.items())
    info["ref_duplicate_seats"] = sum(n - 1 for n in cref.values() if n > 1)
    if newdup:
        pos = next(iter(newdup))
        bad.append(f"(b) {info['new_duplicate_seats']} seat(s) share a site the REF did not share (e.g. {pos} held by {allc[pos]} seats)")
    a, b = json.loads(json.dumps(plan)), json.loads(json.dumps(ref))
    for x, y in ((a, b),):
        ta, tb = x["partition_types"][T], y["partition_types"][T]
        ta.pop("relay_sites", None); tb.pop("relay_sites", None)
        for i in erows:
            for k in ("from_um", "to_um", "regs_um"):
                ta["internal_stations"][i].pop(k, None); tb["internal_stations"][i].pop(k, None)
    if a != b:
        diff = [k for k in set(a) | set(b) if k != "partition_types" and a.get(k) != b.get(k)] + [k for k in a["partition_types"] if a["partition_types"][k] != b["partition_types"].get(k)]
        ta, tb = a["partition_types"][T], b["partition_types"][T]
        diff += [f"{T}.{k}" for k in set(ta) | set(tb) if ta.get(k) != tb.get(k)]
        bad.append(f"(c) the plan differs from REF outside the intended keys: {sorted(diff)[:6]}")
    info["taps_equal"] = t.get("clock") == r.get("clock")
    if validate:
        import schema
        errs = schema.validate(json.loads(json.dumps(plan)))
        info["schema_errors"] = len(errs)
        bad += [f"(d) schema: {e}" for e in errs[:5]]
    return bad, info


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan"); ap.add_argument("type"); ap.add_argument("--ref", required=True)
    ap.add_argument("--root", default="."); ap.add_argument("--hop", type=float, default=405.0)
    ap.add_argument("--no-validate", action="store_true")
    A = ap.parse_args(argv)
    plan = json.loads(Path(A.plan).read_bytes()); ref = json.loads(Path(A.ref).read_bytes())
    bad, info = check(plan, A.type, ref, A.root, A.hop, not A.no_validate)
    print(json.dumps(info))
    for line in bad:
        print("FAIL " + line)
    print("PASS" if not bad else "FAILED")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
