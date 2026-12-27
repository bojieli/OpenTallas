#!/usr/bin/env python3
"""rank_line_post.py -- RANK-SEAT lines for the point-seated stations of an EXISTING kit (REVIEW-KV3-SYS 12-26, trial arms).

Point-seated stations (istations.tcl `is_place {*u_ist_<bus>_<j>[./]*} x y ist:<bus>` and packed pads `is_place_alt ... ist:<bus>`)
pack all bits of a wide bus round one point (station-grid spiral: a ~100 x 15 um blob for 550 bits); every hop then runs as a
ribbon a few um high with more nets than all M2+M4 tracks (pack_check hot bins; kv3_sys_c w7s 722 hot, DR 113k on M2-M4).

This tool appends to a kit's istations.tcl the SAME rs_rank_line calls the generator writes for plan key
budgets.rank_line_types {<type regex>: {min_bits, span_um, min_um, inserted: true}} (kit_istations.auto_rank_line, RANK_TCL):
each station rank of a bus of >= min_bits on a line of span_um across the travel direction, centred on its planned point,
in bit order.  Geometry and Tcl come from kit_istations.py itself, nothing is re-implemented.  The counted form is the plan
key + kit regeneration; a kit patched by this tool is a TRIAL (DO_NOT_COUNT) unless its owner rules otherwise.

  rank_line_post.py KITDIR TYPE [--min-bits N] [--span-um U] [--min-um M] [--plan kit_plan.json] [--dry-run]

Inputs: KITDIR/istations.tcl, KITDIR/kit_plan.json (or --plan).  Writes istations.tcl (old copy kept as istations.tcl.pre_rankline,
mtime of the original preserved on the new file so make does not re-run earlier steps) and rank_line_post.json (lines, skipped).
Ranks named: u_ist_<bus>_<j>.q (inserted ot_dp_st station) and <pad>.r[j] (+ <pad>.q for the last stage of an ot_dp_dly) of the
packed pads.  Anything else (exact banks, is_bits, per-bit chains, other names) is left alone and listed as skipped.
Must run BEFORE placement (istations.tcl is sourced by face_flops.tcl in PRE_GLOBAL_PLACE).  Refuses a kit that already has
auto lines from this tool.  Exit 0 = written (or dry run), 2 = usage / input error.
"""
import json
import os
import re
import sys
from pathlib import Path

# kit_istations.py comes from this file's own directory, else OT_DIE_PLAN_DIR, else the host's rt/current tree (any main since 11-22
# has auto_rank_line / RANK_TCL), so the single file can be run from a lane folder.
_HERE = Path(__file__).resolve().parent
_DP = next((d for d in (_HERE, Path(os.environ.get("OT_DIE_PLAN_DIR") or "/nonexistent"),
                        Path("/srv/opentallas-scratch2/claude/rt/current/tools/die_plan")) if (d / "kit_istations.py").is_file()), _HERE)
sys.path.insert(0, str(_DP))
import kit_istations as K  # noqa: E402

MARK = "# RANK-LINE-POST (rank_line_post.py)"
PLACE = re.compile(r"^is_place \{\*(u_ist_[A-Za-z0-9_]+?)_(\d+)\[\./\]\*\} (\S+) (\S+) ist:(\S+)\s*$")
ALT = re.compile(r"^is_place_alt \{\*([A-Za-z0-9_]+)\[\./\]r\\\[(\d+)\\\]\\\[\*\} \{([^}]*)\} \{[^}]*\} (\S+) (\S+) ist:(\S+)\s*$")


def stations(text):
    """istations.tcl text -> {bus: [(kind, names, (x, y), line_no)]} in file (= chain) order"""
    out = {}
    for no, ln in enumerate(text.splitlines(), 1):
        m = PLACE.match(ln)
        if m:
            inst, j, x, y, bus = m.groups()
            out.setdefault(bus, []).append(("ist", [f"{inst}_{j}.q"], (float(x), float(y)), no))
            continue
        m = ALT.match(ln)
        if m:
            inst, j, alias, x, y, bus = m.groups()
            names = [f"{inst}.r[{j}]"] + ([f"{inst}.q"] if r"[./]q\[" in alias else [])
            out.setdefault(bus, []).append(("pad", names, (float(x), float(y)), no))
    return out


def plan_lines(t, text, cfg):
    """-> (calls, rows, skipped) for type t (plan partition_types entry)"""
    buses = {b["name"]: b for b in t.get("buses", [])}
    entries = {e["conn"][4:]: e for e in t.get("internal_stations", []) if str(e.get("conn", "")).startswith("bus:")}
    own = dict(t.get("relay_rank_sites") or {})
    for m in re.finditer(r"^rs_rank_line \{([^}]*)\}", text, re.M):   # ranks the generator already put on a line (plan rows, rank_line_types)
        for n in m.group(1).split():
            own[n] = "istations.tcl"
    calls, rows, skipped = [], [], []
    for bus, st in stations(text).items():
        b = buses.get(bus)
        if b is None:
            skipped.append(dict(bus=bus, why="bus not in plan type"))
            continue
        if int(b.get("width", 0)) < cfg["min_bits"]:
            continue
        e = entries.get(bus, {})
        pts = [p for _, _, p, _ in st]
        ends = (e.get("from_um"), e.get("to_um"))
        if st and e.get("regs_um") and len(e["regs_um"]) == len(pts) and [tuple(map(float, r)) for r in e["regs_um"]] == pts[::-1] and len(pts) > 1:
            ends = ends[::-1]        # chain emitted from the face side (out bus launched at the face)
        for k, (kind, names, p, no) in enumerate(st):
            if any(n in own for n in names):
                skipped.append(dict(bus=bus, rank=names[0], why="already on a line (plan relay_rank_sites or a generator rs_rank_line)"))
                continue
            prev = pts[k - 1] if k else ends[0]
            nxt = pts[k + 1] if k + 1 < len(pts) else ends[1]
            rl = K.auto_rank_line(t, p, prev, nxt, b, cfg)
            if not rl:
                skipped.append(dict(bus=bus, rank=names[0], why="no free line of min_um"))
                continue
            calls.append(K.rank_line_call(names, rl[0], rl[1]))
            rows.append(dict(bus=bus, kind=kind, rank=names[-1], at=list(p), line_um=[list(rl[0][:2]), list(rl[0][2:])], order=rl[1], src_line=no))
    return calls, rows, skipped


def main(argv):
    args = list(argv)
    opt = {}
    for k in ("--min-bits", "--span-um", "--min-um", "--plan"):
        if k in args:
            i = args.index(k)
            if i + 1 >= len(args):
                raise SystemExit(f"{k} needs a value")
            opt[k] = args[i + 1]
            del args[i:i + 2]
    dry = "--dry-run" in args
    args = [a for a in args if a != "--dry-run"]
    if len(args) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    kd, tn = Path(args[0]), args[1]
    ist = kd / "istations.tcl"
    plan = Path(opt.get("--plan") or kd / "kit_plan.json")
    if not ist.is_file() or not plan.is_file():
        print(f"rank_line_post: missing {ist if not ist.is_file() else plan}", file=sys.stderr)
        return 2
    text = ist.read_text()
    if MARK in text:
        print("rank_line_post: istations.tcl already carries RANK-LINE-POST lines; start from istations.tcl.pre_rankline", file=sys.stderr)
        return 2
    raw = json.loads(plan.read_text())
    t = (raw.get("partition_types") or {}).get(tn)
    if t is None:
        print(f"rank_line_post: type {tn} not in {plan}", file=sys.stderr)
        return 2
    cfg = K.rank_line_cfg(raw.get("budgets"), tn) or dict(min_bits=K.RANK_LINE_MIN_BITS, span_um=K.RANK_LINE_SPAN_UM, min_um=K.RANK_LINE_MIN_UM)
    if "--min-bits" in opt:
        cfg["min_bits"] = int(opt["--min-bits"])
    if "--span-um" in opt:
        cfg["span_um"] = float(opt["--span-um"])
    if "--min-um" in opt:
        cfg["min_um"] = float(opt["--min-um"])
    calls, rows, skipped = plan_lines(t, text, cfg)
    rep = dict(type=tn, cfg=cfg, plan=str(plan), lines=rows, skipped=skipped, n_lines=len(calls))
    print(f"rank_line_post: {tn}: {len(calls)} station ranks on lines (min_bits {cfg['min_bits']}, span {cfg['span_um']} um), {len(skipped)} skipped")
    per = {}
    for r in rows:
        per[r["bus"]] = per.get(r["bus"], 0) + 1
    for bus, n in sorted(per.items()):
        print(f"rank_line_post:   {bus}: {n} ranks")
    for s_ in skipped:
        print(f"rank_line_post:   SKIP {s_.get('bus')} {s_.get('rank', '')}: {s_['why']}")
    if dry or not calls:
        return 0
    st = ist.stat()
    bak = kd / "istations.tcl.pre_rankline"
    if not bak.exists():
        bak.write_text(text)
        os.utime(bak, (st.st_atime, st.st_mtime))
    head = "" if "proc rs_rank_line " in text else K.RANK_TCL + "\n"
    add = f"{MARK}: {len(calls)} lines, cfg {json.dumps(cfg, sort_keys=True)}\n" + head + "\n".join(calls) + "\n"
    # before the station-record channel is closed (rs_rank_line writes to is_fh; C3X-LEPE 12-26: lepe stopped at 3_3 "can not find
    # channel named file4" when the lines sat after `close $is_fh`), and so before the GENBUG-1 coverage gate (SEAT-MISS counted)
    i = text.find("\nis_coverage_gate")
    head_end = i if i >= 0 else len(text)
    c = text.rfind("\nclose $is_fh", 0, head_end)
    at = c if c >= 0 else i
    new = text[:at + 1] + add + text[at + 1:] if at >= 0 else text + ("" if text.endswith("\n") else "\n") + add
    ist.write_text(new)
    os.utime(ist, (st.st_atime, st.st_mtime))
    (kd / "rank_line_post.json").write_text(json.dumps(rep, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
