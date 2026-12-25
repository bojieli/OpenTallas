#!/usr/bin/env python3
"""LANDFACE (QC-R3-STREET 11-29, class C-STREET, QC cbn_q00 landing pile): no landing-pad segment on a dense core pin window.

Measured cause (cbn_q00__cld7bf7197, QC-R3-LOCKUP probe_cbn on rt 59deba30ed38, epyc13, 5_1_grt congestion.rpt):
  * 40,936 of 45,231 GRT overflow (90.5 %) sits 0-25 um in front of the u_t00 W-face n_a window (x < 103.68,
    y 768.68-869.68, 514 pins = 5.1 pins/um).
  * The pile is the R8 landing pad of na_i00: bind emits 514 x `ot_dp_dly #(.W(1), .D(12)) u_pd12_na_i00_<j>` after the
    lane's plan-sited stations (u_lpad_na_i00), read by the core-pin pipe register u_pc_nk_u_t_0_0_n_a (FIRM at the pins,
    core_input_anchor; listed in ot_face_flops.txt).  kit_dly_lockup (budgets.r_dly_lockup cbn_, seg 8) cuts each line 6+6
    with one hop latch; dly_spread's SEGMENT form (dly_spread.tcl, ga / gb) seats a latch-delimited group that touches an
    anchor ON that anchor: sg0 on the last lpad station, sg1 on u_pc_nk at the window, one 684-um hop between them
    (OT_DLY_SPREAD fail 514).  b150 dump: 3,084 sg1 DFFs + 514 pc_nk + 513 lk_nk in x 84-100, y 760-873.
  * Control cbf_q00__cl1b5a6458 (same core and windows, street 86.4 um vs 103.68): no u_pd line, 0 overflow at the W face.
    So the street depth is not the cause and widening it fixes nothing.

Rule (by construction, 0 cycles, no bind change):
  LANDFACE  a non-tail landing-pad line u_pd<D>_<bus>_<j> of a station bus captured by a core pin window of >= DENSE_PPUM
            pins/um, read by a FIRM core-pin pipe register (u_pc_nk_*), and cut by the kit's lockup form into >= 2 segments
            with no out latch: its last segment sits on the window.  Fix: budgets.r_dly_lockup.<family base>.out_latch_re
            += that reader (kit_dly_lockup core_re): the line gets the out latch u_fl_<base>_o, so no group touches the
            anchor; the segments spread between the last station and the window (sg1 at half the route under seg 8) and
            the window keeps only the pipe register + its pin latch, the cbf form.  +1 latch per bit (514 per type),
            not +(D-1).
Not findings: a type with no r_dly_lockup entry; a line kit_dly_lockup leaves in one segment (no hop latch: dly_spread
spreads it); a line read directly by the core pin (no anchor: the last group floats).  Lines of a type that a reader
regex already covers are reported as fixed.  The key is written on the family entry (one op per family entry), so the
family's seg / inst_seg / r2r_margin_ps keep reaching the type, and a type name never becomes a prefix key.
Pins: route_supply.core_pins (pins_file via plan dir + --ref-dirs + --repo).  Pad lines and readers: the type's bound RTL
(--bound-rtl DIR: <module>__<type>.sv, <module>.sv or <type>.sv, e.g. a row gate's bind/rtl).
Open (not modelled here): tail copies under tail_groups > 0 (tail_copy_anchor puts the last group at the pin); unsplit
lines next to other u_fl_ latches (clock.zl_lockup).

  landface.py check PLAN --bound-rtl DIR [--types RE] [--ref-dirs D ...] [--repo DIR] [--out JSON]
  landface.py fix   PLAN --bound-rtl DIR --types T1,T2 --out-plan P --ops OPS [--ledger L] [--ref-dirs ...] [--repo DIR]
street_lanes.py check / fix --landface --bound-rtl DIR run the same rule.
"""
import argparse
import copy
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import route_supply as RS  # noqa: E402
from kit_dly_lockup import TAIL_MARK, seg_sizes  # noqa: E402

DENSE_PPUM = 3.0          # pins/um: the n_a / n_b / t_out / n_y windows of the A0 nk core are 5.1
READER_RE = re.compile(r"u_pc_nk_\w+")     # FIRM core-pin pipe registers (core_input_anchor)
PAD_LINE = re.compile(r"^\s*ot_dp_dly(?:_keep)?\s+#\(\s*\.W\(\s*(\d+)\s*\)\s*,\s*\.D\(\s*(\d+)\s*\)\s*\)\s+"
                      r"(u_pd\d+_\w+)\s*\(\s*\.clk\([^)]*\)\s*,\s*\.d\(\s*(\w+)_q\[(\d+)\]\s*\)\s*,\s*\.q\(\s*(\w+)\s*\)(.*)$", re.M)
DLY_INST = re.compile(r"^\s*ot_dp_dly(?:_keep)?\s+#\([^;]*?\)\s+(\w+)\s*\((.*?)\);", re.M | re.S)


def pad_lines(txt):
    """{in-bus: [(inst, D, reader)]} of the bound RTL's non-tail landing pads `.d(<bus>_q[j])`; reader = the u_pc_nk_*
    register whose .d reads the pad's q wire (None when the q goes elsewhere, e.g. straight to a core pin or a tail copy)"""
    readers = {}
    for m in DLY_INST.finditer(txt):
        if READER_RE.fullmatch(m.group(1)):
            d = re.search(r"\.d\((.*?)\)\s*,\s*\.q\(", m.group(2), re.S)
            for w in re.findall(r"[A-Za-z_]\w*", d.group(1) if d else ""):
                readers.setdefault(w, m.group(1))
    out = defaultdict(list)
    for m in PAD_LINE.finditer(txt):
        if TAIL_MARK in m.group(7):
            continue
        out[m.group(4)].append((m.group(3), int(m.group(2)), readers.get(m.group(6))))
    return out


def lockup_cfg(budgets, tn):
    """the r_dly_lockup entry gen_phys.dly_lockup_cfg reads for tn (longest base wins): (base, raw entry) or (None, None)"""
    v = budgets.get("r_dly_lockup") or {}
    hit = [b for b in v if b and str(tn).startswith(b)]
    if not hit:
        return None, None
    b = max(hit, key=len)
    return b, dict(v[b] or {})


def segments(name, D, entry):
    """kit_dly_lockup's segment sizes of a non-tail u_pd line under `entry` (seg, inst_seg, pad_min_stations)"""
    seg = min(int(entry.get("seg", 8)), int((entry.get("inst_seg") or {}).get(name, 10 ** 9)))
    pms = int(entry.get("pad_min_stations") or 0)
    if pms > 0:
        seg = min(seg, max(1, D // pms))
    return seg_sizes(D, seg)


def out_latched(reader, entry):
    rx = entry.get("out_latch_re")
    return bool(rx and reader and re.fullmatch(rx, reader))


def windows(t, die_dir, repo):
    """{(core inst, pin bus): dict(face, lo, hi, n, ppum)} of every hard core of the type (pins in the type frame)"""
    out = {}
    for h in t.get("hard_cores") or []:
        pl = RS.core_pins(h, die_dir, repo)
        if not pl:
            continue
        x0, y0 = map(float, h["origin_um"][:2])
        w, hh = RS.placed_dims(h.get("orient"), *map(float, h["outline_um"][:2]))
        fb = defaultdict(list)
        for bus, x, y in pl:
            u, v = x - x0, y - y0
            f = min([(u, "W"), (w - u, "E"), (v, "S"), (hh - v, "N")])[1]
            fb[(f, bus)].append(y if f in "EW" else x)
        for (f, bus), v in fb.items():
            lo, hi = min(v), max(v)
            cur = out.get((h["inst"], bus))
            if cur is None or len(v) > cur["n"]:
                out[(h["inst"], bus)] = dict(face=f, lo=lo, hi=hi, n=len(v), ppum=len(v) / max(hi - lo, 1.0))
    return out


def findings(raw, tn, t, rtl_txt, die_dir, repo):
    """LANDFACE findings of one type (+ LANDFACE-NO-PINS when a station's capture core has no pins file)"""
    out = []
    W = windows(t, die_dir, repo)
    pads = pad_lines(rtl_txt) if rtl_txt else {}
    base, entry = lockup_cfg(raw.get("budgets") or {}, tn)
    cores = {h["inst"] for h in t.get("hard_cores") or []}
    nopins = set()
    for e in t.get("internal_stations") or []:
        conn, cap = e.get("conn", ""), str(e.get("capture", ""))
        if not conn.startswith("bus:") or "." not in cap:
            continue
        core, pin = cap.split(".", 1)
        win = W.get((core, pin))
        if win is None:
            if core in cores and not any(k[0] == core for k in W):
                nopins.add(core)
            continue
        if win["ppum"] < DENSE_PPUM or entry is None:
            continue
        bus = conn[4:]
        hit = [(n, d, r) for n, d, r in pads.get(bus) or [] if r and len(segments(n, d, entry)) > 1 and not out_latched(r, entry)]
        if not hit:
            continue
        rd = sorted({r for _n, _d, r in hit})
        out.append(dict(rule="LANDFACE", bus=bus, core=core, pin=pin, face=win["face"], window=[round(win["lo"], 3), round(win["hi"], 3)],
                        ppum=round(win["ppum"], 2), lines=len(hit), D=max(d for _n, d, _r in hit), readers=rd, lockup_base=base,
                        seg=int(entry.get("seg", 8)), end_stages=max(segments(n, d, entry)[-1] for n, d, _r in hit),
                        end_flops=sum(segments(n, d, entry)[-1] for n, d, _r in hit)))
    for c in sorted(nopins):
        out.append(dict(rule="LANDFACE-NO-PINS", core=c, why="capture core has no resolvable pins_file (--ref-dirs / --repo)"))
    return out


def fix_type(raw, tn, t, rtl_txt, die_dir, repo, log):
    """LANDFACE fix in place on raw: the readers join budgets.r_dly_lockup.<base>.out_latch_re -> plan_ops.v1 replace ops"""
    lf = [x for x in findings(raw, tn, t, rtl_txt, die_dir, repo) if x["rule"] == "LANDFACE"]
    if not lf:
        return []
    B = raw["budgets"]
    base = lf[0]["lockup_base"]
    old = copy.deepcopy(B["r_dly_lockup"][base])
    e = B["r_dly_lockup"][base]
    have = e.get("out_latch_re") or ""
    add = sorted({r for x in lf for r in x["readers"]} - ({r for x in lf for r in x["readers"] if have and re.fullmatch(have, r)}))
    e["out_latch_re"] = "|".join(([f"(?:{have})"] if have else []) + [re.escape(r) for r in add])   # a hand-written key stays one alternative
    re.compile(e["out_latch_re"])
    for x in lf:
        log.append(dict(rule="LANDFACE", bus=x["bus"], D=x["D"], lines=x["lines"], end_stages_before=x["end_stages"],
                        base=base, out_latch_re=e["out_latch_re"], latches_added=x["lines"]))
    return [dict(op="replace", path=f"/budgets/r_dly_lockup/{base.replace('~', '~0').replace('/', '~1')}", old=old, value=copy.deepcopy(e))]


def merge_ops(ops, new):
    """one op per path: the first old (base plan), the last value"""
    for o in new:
        hit = next((p for p in ops if p["path"] == o["path"]), None)
        if hit is None:
            ops.append(o)
        else:
            hit["value"] = o["value"]
    return ops


def _rtl(bound_dir, tn, t):
    if not bound_dir:
        return None
    m = t.get("module")
    for nm in ((f"{m}__{tn}" if m else None), m, tn):     # bind names a shared module's per-type copy <module>__<type>.sv
        if nm and (Path(bound_dir) / f"{nm}.sv").is_file():
            return (Path(bound_dir) / f"{nm}.sv").read_text()
    return None


def _setup(a):
    RS.REF_DIRS[:] = [str(Path(a.plan).resolve().parent)] + list(a.ref_dirs or [])
    return Path(a.plan).resolve().parent, Path(a.repo or HERE.parents[1])


def check_plan(raw, a, types_re=None):
    die_dir, repo = _setup(a)
    pat = re.compile(types_re or ".")
    rep = {}
    for tn in sorted(raw["partition_types"]):
        if not pat.search(tn):
            continue
        t = raw["partition_types"][tn]
        txt = _rtl(a.bound_rtl, tn, t)
        try:
            f = findings(raw, tn, t, txt, die_dir, repo)
        except Exception as ex:  # noqa: BLE001
            f = [dict(rule="ERROR", why=f"{type(ex).__name__}: {ex}")]
        if txt is None and any(e.get("conn", "").startswith("bus:") for e in t.get("internal_stations") or []):
            f.append(dict(rule="LANDFACE-NO-RTL", why=f"no bound RTL for {t.get('module') or tn} in {a.bound_rtl}"))
        if f:
            rep[tn] = f
    return rep


def cmd_check(a):
    raw = json.loads(Path(a.plan).read_text())
    rep = check_plan(raw, a, a.types)
    for tn, f in rep.items():
        print(f"{tn}: " + " ".join(f"{k}={v}" for k, v in sorted(Counter(x["rule"] for x in f).items())))
        for x in f:
            if x["rule"] == "LANDFACE":
                print(f"   LANDFACE {x['bus']} -> {x['core']}.{x['pin']} {x['face']} {x['window']} {x['ppum']}/um: {x['lines']} x D{x['D']} "
                      f"read by {','.join(x['readers'])}; last segment {x['end_stages']} stages/bit on the window ({x['end_flops']} flops), "
                      f"base {x['lockup_base']} seg {x['seg']}")
    if a.out:
        Path(a.out).write_text(json.dumps(dict(schema="opentallas.landface.check.v1", plan=a.plan,
                                               plan_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(),
                                               bound_rtl=a.bound_rtl, types=rep), indent=1) + "\n")
    return 0


def cmd_fix(a):
    raw = json.loads(Path(a.plan).read_text())
    die_dir, repo = _setup(a)
    ops, ledger = [], {}
    for tn in [x for x in a.types.split(",") if x]:
        t = raw["partition_types"][tn]
        txt = _rtl(a.bound_rtl, tn, t)
        if txt is None:
            raise SystemExit(f"landface fix: no bound RTL for {tn} in {a.bound_rtl}")
        pre = findings(raw, tn, t, txt, die_dir, repo)
        log = []
        merge_ops(ops, fix_type(raw, tn, t, txt, die_dir, repo, log))
        post = findings(raw, tn, t, txt, die_dir, repo)
        ledger[tn] = dict(log=log, before=Counter(x["rule"] for x in pre), after=Counter(x["rule"] for x in post), after_findings=post)
        print(f"{tn}: before {dict(Counter(x['rule'] for x in pre))} after {dict(Counter(x['rule'] for x in post))}")
        for r in log:
            print("   ", r)
    Path(a.out_plan).write_text(json.dumps(raw) + "\n")
    Path(a.ops).write_text(json.dumps(dict(schema="plan_ops.v1", tool="tools/die_plan/landface.py", base=a.plan,
                                           base_sha256=hashlib.sha256(Path(a.plan).read_bytes()).hexdigest(), ops=ops)) + "\n")
    if a.ledger:
        Path(a.ledger).write_text(json.dumps(ledger, indent=1, default=list) + "\n")
    return 0


def add_args(p):
    p.add_argument("--bound-rtl", help="dir of the bound type RTL (<module>.sv), e.g. a row gate's bind/rtl")
    p.add_argument("--ref-dirs", nargs="*", default=[], help="extra dirs the hard cores' pins_file resolves against")
    p.add_argument("--repo", help="repo root for pins_file (default: this tree)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("plan"); c.add_argument("--types"); c.add_argument("--out"); add_args(c)
    f = sub.add_parser("fix"); f.add_argument("plan"); f.add_argument("--types", required=True)
    f.add_argument("--out-plan", required=True); f.add_argument("--ops", required=True); f.add_argument("--ledger"); add_args(f)
    a = ap.parse_args(argv)
    return dict(check=cmd_check, fix=cmd_fix)[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
