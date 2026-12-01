#!/usr/bin/env python3
"""KV row PC-HSL (KVT-PC-HSL 12-01): compact host slices and unmerged per-core relay copies on every kv3_pc type.

Measured on the first C2 pc kit (kv3_pc_v1__cl7f648944__r8e7d31598, 3_4, TT -412 ps, 1147 failing paths with > 200 um repeater
loops):
 1. each u_hslN slice is anchored at two faces of its core (host command/response on the controller face, landing words on a
    side face) and at the die-side station chain; wirelength GPL spread its control registers over 300-700 um (u_test at the
    controller face, fault / verified / owner state up to 560 um away), so every single-cycle control net crossed the slice
    several times through 16-27 repeaters.  -> one SOFT GPL region per slice (released before DPL) just outside the
    controller face, holding the boot switch, static arbiter (not the landing capture rank 'a'), command / response pin
    registers and the status injection registers; the station ring stays free.
 2. synthesis (opt_merge) folded the per-core ot_dp_dly relay copies (u_d1_slg_o_pc<q> broadcast bits, u_y_xd_kvpc<q>_pc_pc /
    cfg_stack) into one flop that then drives cores up to 1.5 mm apart (and their FIRM rank seats match no register).
    -> keep_duplicate_modules ot_dp_dly: every declared copy stays a flop.
 3. the boot-config CDC FIFOs of PC 2 / 3 sat at the core pins, 830-950 um of logic wire from the landing delay line.
    -> soft regions half way.  The y_est pass flop -> same.
No netlist function, latency or constraint change (placement regions and a synthesis keep).  Geometry is derived from each
type's hard-core pin table.

usage: rows_kv_pchsl.py IN OUT REPORT [--only T1,T2] [--no-keep] [--no-bcdc]   (run in a die tree / launch tree)"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROWPFX = "pchsl_"
SLICE_W, SLICE_H, SLICE_UTIL = 260.0, 170.0, 0.4
FACE_GAP, EDGE = 3.0, 6.0


def centre(tab, port):
    v = list(tab[port].values())
    return sum(p[0] for p in v) / len(v), sum(p[1] for p in v) / len(v)


def slice_box(hes, her, core_mid_y, w, h):
    """box just outside the core face that carries the controller pins"""
    x = (hes[0] + her[0]) / 2
    y = (hes[1] + her[1]) / 2
    x0 = min(max(x - SLICE_W / 2, EDGE), w - SLICE_W - EDGE)
    if y > core_mid_y:                       # controller face on the core's north side: region above it
        y0 = y + FACE_GAP
        y1 = min(y0 + SLICE_H, h - EDGE)
    else:
        y1 = y - FACE_GAP
        y0 = max(y1 - SLICE_H, EDGE)
    return [round(v, 2) for v in (x0, y0, x0 + SLICE_W, y1)]


def regions(t, tab_of, opts):
    cores = {h["inst"]: h for h in t["hard_cores"] if re.fullmatch(r"kvpc\d", h["inst"])}
    if sorted(cores) != [f"kvpc{i}" for i in range(4)]:
        raise SystemExit(f"PC-HSL: expected kvpc0..3, got {sorted(cores)}")
    w, h = t["outline_um"]
    out, pins = [], {}
    for i in range(4):
        tab = tab_of(cores[f"kvpc{i}"])
        pins[i] = tab
        hes, her, les = centre(tab, "pc__hes"), centre(tab, "pc__her"), centre(tab, "pc__land_es")
        oy = cores[f"kvpc{i}"].get("origin_um")
        if oy is None:
            raise SystemExit(f"PC-HSL: kvpc{i} has no origin_um")
        ys = [p[1] for port in tab.values() for p in port.values()]
        mid = (min(ys) + max(ys)) / 2
        box = slice_box(hes, her, mid, w, h)
        out.append(dict(name=f"{ROWPFX}hsl{i}", kind="soft", util=SLICE_UTIL, box_um=box,
                        inst_re=rf"^u_bound\.u_hsl{i}\.(u_slice\.u_boot\.|u_slice\.u_static\.(?!a\[)|ctrl_es\[|ctrl_er_q|"
                                r"cmp_|hbm_rn|lpc_status|sko\[|sdo\[|soo\[|sfo\[)",
                        note=f"KVT-PC-HSL: host slice {i} compact outside the kvpc{i} controller face (pc__hes {hes[0]:.0f},{hes[1]:.0f}; "
                             f"pc__land_es {les[0]:.0f},{les[1]:.0f})"))
    if opts.get("bcdc"):
        ld_y = 600.0                          # landing delay line dl of u_slg (middle band, east of the row macros)
        for q, (x0, x1) in ((2, (790.0, 880.0)), (3, (575.0, 665.0))):
            gy = centre(pins[q], "i_grp_c")[1]
            yc = (ld_y + gy) / 2
            out.append(dict(name=f"{ROWPFX}bcdc{q}", kind="soft", util=0.4, cone="exact",
                            box_um=[x0, round(yc - 45, 2), x1, round(yc + 35, 2)],
                            inst_re=rf"^u_bound\.u_slg\.u_core\.u_bcdc{q}\.",
                            note=f"KVT-PC-HSL: boot-config FIFO of PC {q} half way between the landing delay line and the core pins"))
    # the chain-head group (qkd_kvs_grp_h_*) already has its second y_est copy (xe1b); only the plain group has one flop for four cores
    if any(c.get("inst") == "slg" and c.get("module") == "qkd_kvs_grp_r2c" for c in t.get("contents") or []):
        e = [centre(pins[i], "x__est__0_1") for i in range(4)]
        ex = sum(p[0] for p in e) / 4
        ey = (min(p[1] for p in e) + max(p[1] for p in e)) / 2
        out.append(dict(name=f"{ROWPFX}yest", kind="soft", util=0.3, cone="exact",
                        box_um=[round(ex - 25, 2), round(ey - 30, 2), round(ex + 35, 2), round(ey + 30, 2)],
                        inst_re=r"^u_bound\.u_slg\.xe1\[0\]",
                        note="KVT-PC-HSL: the y_est pass flop feeds all four core pins: minimax seat"))
    return out


def apply(plan, plan_dir, opts, tab_of=None):
    if tab_of is None:
        import relay_depth as RD

        def tab_of(hc):
            return RD._pin_table(hc, plan_dir)
    done = {}
    only = opts.get("only")
    for tn, t in sorted(plan["partition_types"].items()):
        if not tn.startswith("kv3_pc") or (only and tn not in only):
            continue
        have = t.get("place_regions") or []
        if any(r["name"].startswith(ROWPFX) for r in have):
            raise SystemExit(f"PC-HSL {tn}: the row is already applied")
        new = regions(t, tab_of, opts)
        t["place_regions"] = have + new
        if opts.get("keep"):
            t["keep_duplicate_modules"] = sorted(set(t.get("keep_duplicate_modules") or []) | {"ot_dp_dly"})
        done[tn] = {r["name"]: r["box_um"] for r in new}
    if not done:
        raise SystemExit("PC-HSL: no kv3_pc type in the plan")
    return done


def main(argv):
    src, dst, rep = argv[:3]
    opts = {"keep": "--no-keep" not in argv, "bcdc": "--no-bcdc" not in argv,
            "only": set(argv[argv.index("--only") + 1].split(",")) if "--only" in argv else None}
    for d in (Path(__file__).resolve().parent, Path.cwd() / "tools" / "die_plan"):
        sys.path.insert(0, str(d))
    raw = open(src, "rb").read()
    plan = json.loads(raw)
    done = apply(plan, Path(src).resolve().parent, opts)
    with open(dst, "w") as f:
        json.dump(plan, f, separators=(",", ":"), ensure_ascii=False)
        f.write("\n")
    json.dump({"row": "PC-HSL", "base_sha256": hashlib.sha256(raw).hexdigest(), "types": done, "intended_drops": []},
              open(rep, "w"), indent=1)
    print(f"PC-HSL: {len(done)} types, {sum(len(v) for v in done.values())} soft regions, keep_duplicate_modules {opts['keep']}")


if __name__ == "__main__":
    main(sys.argv[1:])
