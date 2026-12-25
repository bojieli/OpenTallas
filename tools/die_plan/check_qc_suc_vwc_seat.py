#!/usr/bin/env python3
"""check_qc_suc_vwc_seat.py PLAN TYPE --ref REF_PLAN [--root DIR] [--reach 100] [--halo 0]   (QC-VWC-SEAT 12-24; run BEFORE any placement)

 (a) the u_vwc bank rows sit within reach of their pins: every remaining u_u_suvm_u_vm8q_u_vwc seat is <= --reach um from the vc box (pins are on its S / W face);
     every u_vwa / u_vwb seat is <= 405 um from its own macro box (the hop knee).  A key left without a seat is placed by GPL at the pins and is reported, not failed.
 (b) no seat of the type lies inside a hard-core box (+halo).
 (c) the taps stay: PLAN differs from REF_PLAN only in partition_types[TYPE].relay_sites (everything else, clock / taps / view_taps / outline / hard cores / other types, byte-equal as JSON),
     and relay_sites of PLAN is a subset of REF's (only deletions of u_vwc keys).
exit 0 = all pass; 1 = a check failed (the failing lines are printed)."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_qc_suc_vwc_seat as R  # noqa: E402


def check(plan, T, ref, root=".", reach=100.0, halo=0.0):
    t = plan["partition_types"][T]
    bx = R.boxes(t, root)
    rs = t.get("relay_sites") or {}
    bad, info = [], {}
    bank = {b: [k for k in rs if k.startswith(f"u_u_suvm_u_vm8q_u_vw{b}/")] for b in "abc"}
    for b, mac in (("a", "u_suvm_u_vm8q_u_va"), ("b", "u_suvm_u_vm8q_u_vb"), ("c", R.VC)):
        lim = reach if b == "c" else 405.0
        far = [k for k in bank[b] if R.dist_to_box(rs[k], bx[mac]) > lim]
        info[f"vw{b}_seats"] = len(bank[b]); info[f"vw{b}_seats_over_{lim:g}um"] = len(far)
        if far:
            bad.append(f"(a) {len(far)} u_vw{b} seats farther than {lim:g} um from {mac} (first {far[0]} {rs[far[0]]})")
    inm = [k for k, v in rs.items() if any(R.inside(v, b, halo) for b in bx.values())]
    info["seats_inside_a_macro"] = len(inm)
    if inm:
        bad.append(f"(b) {len(inm)} relay_sites seats inside a hard-core box (first {inm[0]} {rs[inm[0]]})")
    a = json.loads(json.dumps(plan)); b = json.loads(json.dumps(ref))
    ra = a["partition_types"][T].pop("relay_sites", {}) or {}; rb = b["partition_types"][T].pop("relay_sites", {}) or {}
    if a != b:
        diff = [k for k in set(a) | set(b) if a.get(k) != b.get(k)]
        diff += [k for k in set(a["partition_types"]) | set(b["partition_types"]) if a["partition_types"].get(k) != b["partition_types"].get(k)]
        bad.append(f"(c) the plan differs from the reference outside {T}.relay_sites: {sorted(diff)[:6]}")
    added = [k for k in ra if k not in rb or ra[k] != rb[k]]
    gone = [k for k in rb if k not in ra]
    info["relay_sites_dropped"] = len(gone); info["relay_sites_added_or_moved"] = len(added)
    if added:
        bad.append(f"(c) {len(added)} relay_sites keys added or moved (first {added[0]})")
    if any(not k.startswith(R.BANK) for k in gone):
        bad.append("(c) a relay_sites key outside the u_vwc bank was dropped")
    info["taps_equal"] = plan["partition_types"][T].get("clock") == ref["partition_types"][T].get("clock")
    return bad, info


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("plan"); ap.add_argument("type")
    ap.add_argument("--ref", required=True)
    ap.add_argument("--root", default=".")
    ap.add_argument("--reach", type=float, default=100.0)
    ap.add_argument("--halo", type=float, default=0.0)
    A = ap.parse_args(argv)
    plan = json.loads(Path(A.plan).read_bytes()); ref = json.loads(Path(A.ref).read_bytes())
    bad, info = check(plan, A.type, ref, A.root, A.reach, A.halo)
    print(json.dumps(info))
    for l in bad:
        print("FAIL " + l)
    print("PASS" if not bad else "FAILED")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
