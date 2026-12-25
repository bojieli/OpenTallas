#!/usr/bin/env python3
"""Congestion rungs of the physical loop (thin wrappers; add-only).  Contract: INTERFACE.md physloop.request/response.v1.

    cong_rung.py apply --request phys_request.json --out DIR --rung dens|halo|widen [--rpt congestion.rpt] [--pct 20]

dens  : partial placement blockage (global placement density cap --pct %) over each hot box grown by --margin um.
halo  : hard blockage ring --halo um wide outside the face(s) of the named macro(s) that the hot box touches.
widen : CONG-CHANNEL / PINFACE spots between two macros with a known width: width to add = SIZED FROM THE MAP
        (worst cross-section overflow tracks / usable tracks per um in that box, x --margin-factor, snapped to 8.64 um =
        common multiple of the 54 nm site, the 36 / 48 / 64 nm M3 / M5 / M7 pitches and the 4.32 / 8.64 um PDN stripes).  Writes the cut for
        tools/physloop/cong_widen_plan.py; a live plan change is a plan row, so the result says NEEDS-PLAN-ROW unless
        --private-plan PLAN TYPE is given (private probe copy).
Output: DIR/phys_response.json and, for dens / halo, DIR/cong_spec.txt (applied by cong_probe/cong_edit.tcl to a COPY of
2_floorplan.odb).  Macros never move for dens / halo and rings are only added, so those rungs cannot take space."""
import argparse
import json
import math
import os
import re
import shlex
import socket
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import physio as P  # noqa: E402
import cong_widen_plan  # noqa: E402

CLASSES = ("CONG-CHANNEL", "CONG-PINFACE", "CONG-MACROEDGE")
GRID = 8.64


def parse_rpt(path):
    out = []
    for b in open(path, errors="replace").read().split("violation type:")[1:]:
        m = re.search(r"capacity:\s*(\d+)\s*usage:\s*\d+(?:\s*congestion:\s*(\d+))?", b)
        box = re.search(r"bbox = \(([-\d.]+), ([-\d.]+)\) - \(([-\d.]+), ([-\d.]+)\)", b)
        if m and box:
            x0, y0, x1, y1 = map(float, box.groups())
            out.append(("H" if b.lstrip().startswith("H") else "V", x0, y0, x1, y1, int(m.group(1)), int(m.group(2) or 0)))
    return out


def size_widen(marks, bbox, axis, factor=1.25, grid=GRID):
    """um to add along `axis` (x: vertical wires V crossing a row; y: horizontal wires H crossing a column)."""
    d, key = ("V", 2) if axis == "x" else ("H", 1)
    sel = [m for m in marks if m[0] == d and m[3] >= bbox[0] and m[1] <= bbox[2] and m[4] >= bbox[1] and m[2] <= bbox[3]]
    if not sel:
        return 0.0, {"cross_section_tracks": 0}
    rows = {}
    for m in sel:
        rows[round(m[key], 3)] = rows.get(round(m[key], 3), 0) + m[6]
    worst = max(rows.values())
    caps = sorted(m[5] for m in sel)
    cell = sel[0][3] - sel[0][1]
    per_um = caps[len(caps) // 2] / cell
    um = math.ceil(worst / per_um * factor / grid) * grid
    return round(um, 3), {"cross_section_tracks": worst, "tracks_per_um": round(per_um, 2), "factor": factor}


def dens_lines(q, margin, pct):
    x0, y0, x1, y1 = q["region"]["bbox_um"]
    return ["dens %.3f %.3f %.3f %.3f %d" % (max(0.0, x0 - margin), max(0.0, y0 - margin), x1 + margin, y1 + margin, pct)]


def halo_lines(q, macros, width):
    """ring segments outside the face of each named macro nearest the hot box (spanning the box along the face)."""
    x0, y0, x1, y1 = q["region"]["bbox_um"]
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    out = []
    for name in q["region"].get("between") or []:
        r = macros.get(name.replace("\\", ""))
        if not r:
            continue
        a, b, c, d = r
        face = min((("W", abs(cx - a)), ("E", abs(cx - c)), ("S", abs(cy - b)), ("N", abs(cy - d))), key=lambda t: t[1])[0]
        seg = {"W": (a - width, b, a, d), "E": (c, b, c + width, d), "S": (a, b - width, c, b), "N": (a, d, c, d + width)}[face]
        out.append("halo %.3f %.3f %.3f %.3f" % tuple(max(0.0, v) for v in seg))
    return out


def read_macros(tsv):
    out = {}
    for line in open(tsv).read().splitlines()[1:]:
        f = line.split("\t")
        out[f[0].replace("\\", "")] = tuple(float(v) for v in f[2:6])
    return out


def kit_file(kit, rel_or_path, out):
    """the kit's own file as a local path (copied over ssh when the kit is on another host); None if it has none."""
    path = rel_or_path if os.path.isabs(rel_or_path) else os.path.join(kit["dir"], rel_or_path)
    if os.path.exists(path):
        return path
    if not kit.get("host") or kit["host"] == socket.gethostname():
        return None
    r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", kit["host"], "cat -- " + shlex.quote(path)],
                       capture_output=True, timeout=600)
    if r.returncode:
        return None
    local = os.path.join(out, "kit_" + os.path.basename(path))
    with open(local, "wb") as f:
        f.write(r.stdout)
    return local


def verify_spec(req, spec):
    """autoloop rebuild contract: ONE shell command that prints AUTOLOOP_KIT <host> <dir> (a private probe of a copy)."""
    k = req["kit"]
    host = k.get("host") or socket.gethostname()
    here = os.path.dirname(os.path.abspath(__file__))
    d = "/srv/opentallas-scratch2/claude/PHYSLOOP/cong/auto/%s_%s_i%s" % (req["die"], req["type"], req.get("iter", 0))
    probe = os.path.join(here, "cong_probe")
    remote = "$HOME/.local/bin/ot-run --hosts %s --mem 48 --threads 8 --dir %s -- bash %s/probe/cong_probe.sh %s %s screen-replace %s/spec.txt" % (
        host, d, d, shlex.quote(k["dir"]), d, d)
    return " && ".join([
        "ssh %s 'mkdir -p %s/probe'" % (host, d),
        "scp -q %s/cong_probe.sh %s/cong_probe_pre.tcl %s/cong_edit.tcl %s:%s/probe/" % (probe, probe, probe, host, d),
        "scp -q %s %s:%s/spec.txt" % (shlex.quote(spec), host, d),
        "ssh %s %s" % (host, shlex.quote(remote)),
        "echo AUTOLOOP_KIT %s %s/kit" % (host, d)])


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["apply"])
    ap.add_argument("--request", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--rung", choices=["dens", "halo", "widen"], required=True)
    ap.add_argument("--rpt")
    ap.add_argument("--macros", help="kit review/macros.tsv (halo rung)")
    ap.add_argument("--pct", type=int, default=20)
    ap.add_argument("--margin", type=float, default=12.0)
    ap.add_argument("--halo", type=float, default=4.32)
    ap.add_argument("--private-plan", nargs=2, metavar=("PLAN", "TYPE"))
    ap.add_argument("--min-share", type=float, default=0.03)
    a = ap.parse_args(argv)
    req = P.load_request(a.request)
    resp = P.new_response(req)
    os.makedirs(a.out, exist_ok=True)
    if a.rung == "widen" and not a.rpt:
        rp = next((r["path"] for r in req["sensor"].get("reports", []) if r.get("path", "").endswith("congestion.rpt")), None)
        a.rpt = rp and kit_file(req["kit"], rp, a.out)
    if a.rung == "halo" and not a.macros:
        a.macros = kit_file(req["kit"], "review/macros.tsv", a.out)
    total = max(1, req["sensor"].get("overflow_total") or 0)
    lines, widen = [], []
    for q in req["requests"]:
        if q["class"] not in CLASSES:
            P.add_result(resp, q["id"], "REFUSED", reason="NOT-MY-CLASS")
            continue
        if q["evidence"].get("overflow", 0) < a.min_share * total:
            P.add_result(resp, q["id"], "ALREADY", reason="")
            continue
        if a.rung == "widen":
            axis = q["region"].get("axis")
            if not (a.rpt and axis and len(q["region"].get("between") or []) == 2 and "(outline)" not in q["region"]["between"]):
                P.add_result(resp, q["id"], "REFUSED", reason="NOT-MY-CLASS")
                continue
            um, why = size_widen(parse_rpt(a.rpt), q["region"]["bbox_um"], axis)
            x0, y0, x1, y1 = q["region"]["bbox_um"]
            cut = round((x0 + x1) / 2 if axis == "x" else (y0 + y1) / 2, 3)
            widen.append((q["id"], axis, cut, um, why))
            continue
        if a.rung == "dens":
            new = dens_lines(q, a.margin, a.pct)
        else:
            new = halo_lines(q, read_macros(a.macros), a.halo) if a.macros else []
        if not new:
            P.add_result(resp, q["id"], "REFUSED", reason="NO-TOOL")
            continue
        lines += new
        P.add_result(resp, q["id"], "APPLIED", tool={"path": "tools/physloop/actions/cong_rung.py", "args": [a.rung]},
                     abs={a.rung: new}, violations=[])
    if lines:
        spec = os.path.join(a.out, "cong_spec.txt")
        open(spec, "w").write("\n".join(dict.fromkeys(lines)) + "\n")
        P.add_output(resp, spec)
        P.set_verify(resp, "grt_probe", verify_spec(req, spec))
    if widen:
        # one cut per channel: spots that share an axis and overlap a cut within one added width take the largest size
        merged = []
        for w in sorted(widen, key=lambda w: -w[3]):
            if not any(m[1] == w[1] and abs(m[2] - w[2]) <= max(m[3], 12.0) for m in merged):
                merged.append(w)
        for rid, axis, cut, um, why in widen:
            m = next(m for m in merged if m[1] == axis and abs(m[2] - cut) <= max(m[3], 12.0))
            knob = {"widen": {"axis": axis, "cut_um": m[2], "add_um": m[3], "sized": m[4]}}
            if not a.private_plan:
                P.add_result(resp, rid, "REFUSED", reason="NEEDS-PLAN-ROW", abs=knob)
                continue
            out = os.path.join(a.out, "plan_widened.json")
            if rid == widen[0][0]:
                src = a.private_plan[0]
                for _, ax, c, d, _w in sorted(merged, key=lambda m: -m[2]):  # high cut first: lower cuts keep their place
                    plan = json.load(open(src))
                    t, _n = cong_widen_plan.stretch(plan["partition_types"][a.private_plan[1]], ax, c, d)
                    viol = cong_widen_plan.violations(plan["partition_types"][a.private_plan[1]], t)
                    if viol:
                        P.add_result(resp, rid, "REFUSED", reason="TAKES-SPACE", violations=viol, abs=knob)
                        break
                    plan["partition_types"][a.private_plan[1]] = t
                    json.dump(plan, open(out, "w"))
                    src = out
                if os.path.exists(out):
                    P.add_output(resp, out)
                    P.set_verify(resp, "rebuild", "gen.py phys on " + out + " then cong_probe.sh screen-replace")
            if not any(r["id"] == rid for r in resp["results"]):
                P.add_result(resp, rid, "APPLIED", tool={"path": "tools/physloop/cong_widen_plan.py", "args": [axis, str(m[2]), str(m[3])]},
                             abs=knob, violations=[])
    P.write_response(resp, a.out)
    print(json.dumps(resp["results"])[:3000])
    return P.exit_code(resp)


if __name__ == "__main__":
    sys.exit(main())
