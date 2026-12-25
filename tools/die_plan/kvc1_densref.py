#!/usr/bin/env python3
"""C5 LINEAGE, PLAN-SPECIFIC one-off (KV-AREA-C1 12-09, pushed from the private gate dir so the publishable arm runs from main): kvc1_densref.py BASE CAND OUT   (cwd = launch tree; KV-AREA-C1 arm A)
A forwarded-clock pin source (landing_contract out clock pins source_clock_port / _tap) that names a tap of the plain base which the
frame-shifted base no longer has (density taps re-solve to another count) stops retap.repoint_type ("neither an old nor a new tap").
Rename it, before normalize, to the shifted-base tap nearest its plain-base site mapped through the declared frame; retap then maps
old -> new as for every other reference.  Nothing else changes."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd() / "tools" / "die_plan"))
import retap as RT, row_normalize as RN, frame_shift as FS


def fix(braw, raw, base_path, cand_path):
    sb = RN.frame_base(braw, raw, base_path)
    plain, shifted, new = RT._plan_taps(braw, str(base_path)), RT._plan_taps(sb, str(base_path)), RT._plan_taps(raw, str(cand_path))
    done = []
    for tn, t in raw["partition_types"].items():
        decl = (raw.get("frame_shift_um") or {}).get(tn)
        pins = (((t.get("clock") or {}).get("landing_contract") or {}).get("pins") or [])
        refs = [(q, k) for q in pins if q.get("kind") == "clock" and q.get("dir") == "out" for k in RT.FWD_KEYS if q.get(k) and q.get(k) != "clk"]
        if not decl or not refs:
            continue
        old = {n for n, _, _ in shifted(tn)}
        names = {n for n, _, _ in new(tn)}
        for q, k in refs:
            s = q[k]
            fresh = {x.get("name") for x in (t.get("clock") or {}).get("added_taps") or [] if isinstance(x, dict)}
            if s in old or (s in names and s in fresh):
                continue     # KVC1-B: a name the shifted base lacks but the new table reuses must be renamed too (landremap reads OLD names)
            site = {n: (x, y) for n, x, y in plain(tn)}
            if s not in site:
                continue                                  # unknown on the plain base too: retap reports it
            x, y = FS.point_fn(decl)(site[s][0]), site[s][1]
            n, nx, ny = min(shifted(tn), key=lambda r: (abs(r[1] - x) + abs(r[2] - y), r[0]))
            q[k] = n
            done.append(dict(type=tn, pin=q["name"], key=k, was=s, now=n, um=round(abs(nx - x) + abs(ny - y), 1)))
    return done


if __name__ == "__main__":
    base, cand, out = map(Path, sys.argv[1:4])
    braw, raw = json.loads(base.read_text()), json.loads(cand.read_text())
    done = fix(braw, raw, base.absolute(), cand.absolute())
    out.write_text(json.dumps(raw, separators=(",", ":")) + "\n")
    print("KV_DENSREF renamed", len(done), json.dumps(done)[:600])
